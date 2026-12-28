#!/usr/bin/env python3
"""Stage a sha256-verified resilience mirror of Tier A sample files for Hugging Face."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "data" / "samples.json"
DEFAULT_OUTPUT = ROOT / "build" / "hf-samples"
HF_REPO_ID = "awesome-aeco/aeco-sample-files"
ALLOWED_TIER_A_LICENCES = {"CC-BY-4.0", "MIT", "CC0-1.0"}
ALLOWED_TIER_B_LICENCES = {"CC-BY-ND-4.0"}
LICENSE_CANDIDATES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "COPYING")
USER_AGENT = "awesome-aeco-samples-mirror"

ROOT_README = """---
pretty_name: Awesome AECO Sample Files (Resilience Mirror)
tags:
  - aeco
  - bim
  - openbim
  - ifc
  - bcf
  - ids
  - xer
---

# Awesome AECO Sample Files (Resilience Mirror)

Byte-identical resilience mirror of openly licensed AECO sample files indexed in [`awesome-aeco/Awesome-AECO`](https://github.com/awesome-aeco/Awesome-AECO) (`data/samples.json`).

**Important:** This mirror does **not** re-license any file. Every file retains its original license and attribution from its upstream repository, documented in each `<owner>/<repo>/LICENSE` and `<owner>/<repo>/SOURCE.md`.

## Mirrored Origins

| Origin Repository | Commit | Files | Licences |
| --- | --- | ---: | --- |
{origin_rows}
"""


def fetch_bytes(url: str, timeout: int = 120) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def parse_owner_repo(repo_url: str) -> tuple[str, str]:
    parts = urllib.parse.urlparse(repo_url).path.strip("/").split("/")
    if len(parts) < 2:
        raise ValueError(f"Cannot parse owner/repo from {repo_url!r}")
    return parts[0], parts[1]


def fetch_origin_license(owner: str, repo: str, commit: str, timeout: int) -> tuple[str, bytes] | None:
    for name in LICENSE_CANDIDATES:
        url = f"https://raw.githubusercontent.com/{owner}/{repo}/{commit}/{name}"
        try:
            data = fetch_bytes(url, timeout=timeout)
            if data.strip():
                return name, data
        except urllib.error.HTTPError:
            continue
    return None


def verify_sample(s: dict[str, Any], data: bytes) -> None:
    if len(data) != s["bytes"]:
        raise ValueError(f"{s['id']}: size {len(data)} != recorded {s['bytes']}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != s["sha256"]:
        raise ValueError(f"{s['id']}: sha256 {digest} != recorded {s['sha256']}")
    head = data[:200].decode("latin-1")
    if s["format"] == "ifc" and not head.startswith("ISO-10303-21"):
        raise ValueError(f"{s['id']}: not a valid IFC STEP file (possible LFS pointer)")
    if s["format"] == "bcf" and data[:2] != b"PK":
        raise ValueError(f"{s['id']}: not a valid BCF zip archive")


def stage_mirror(
    manifest_path: Path,
    output_dir: Path,
    include_tier_b: bool,
    timeout: int,
) -> list[dict[str, Any]]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    allowed_licences = set(ALLOWED_TIER_A_LICENCES)
    if include_tier_b:
        allowed_licences |= ALLOWED_TIER_B_LICENCES

    selected = [
        s
        for s in manifest.get("files", [])
        if (s.get("tier") == "A" or (include_tier_b and s.get("tier") == "B"))
        and s.get("licence") in allowed_licences
    ]

    output_dir.mkdir(parents=True, exist_ok=True)
    by_origin: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    retrieved_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    for s in selected:
        owner, repo = parse_owner_repo(s["repository"])
        commit = s["commit"]
        rel_path = Path(owner) / repo / s["path"]
        dest = output_dir / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)

        data = fetch_bytes(s["url_pinned"], timeout=timeout)
        verify_sample(s, data)
        dest.write_bytes(data)

        by_origin[(owner, repo, commit)].append(s)
        print(f"ok   {s['id']} -> {rel_path} ({len(data)} bytes)")

    origin_rows: list[str] = []
    for (owner, repo, commit), items in sorted(by_origin.items()):
        repo_dir = output_dir / owner / repo
        lic_res = fetch_origin_license(owner, repo, commit, timeout=timeout)
        if lic_res is not None:
            lic_name, lic_bytes = lic_res
            (repo_dir / "LICENSE").write_bytes(lic_bytes)
            lic_note = f"Copied from upstream `{lic_name}` at `{commit}`."
        else:
            lic_note = "No root LICENSE file at upstream commit; see per-file `licence` and `attribution` below."

        licences_str = ", ".join(sorted({i["licence"] for i in items}))
        source_lines = [
            f"# Source Attribution: `{owner}/{repo}`",
            "",
            f"- **Origin Repository:** https://github.com/{owner}/{repo}",
            f"- **Pinned Commit:** `{commit}`",
            f"- **Retrieved At:** `{retrieved_at}`",
            f"- **License Note:** {lic_note}",
            "",
            "## Mirrored Files",
            "",
            "| ID | Path | Licence | Bytes | SHA-256 |",
            "| --- | --- | --- | ---: | --- |",
        ]
        for i in items:
            source_lines.append(
                f"| `{i['id']}` | `{i['path']}` | `{i['licence']}` | {i['bytes']} | `{i['sha256']}` |"
            )
        (repo_dir / "SOURCE.md").write_text("\n".join(source_lines) + "\n", encoding="utf-8")

        origin_rows.append(
            f"| [`{owner}/{repo}`](https://github.com/{owner}/{repo}) | `{commit[:12]}` | {len(items)} | `{licences_str}` |"
        )

    (output_dir / "README.md").write_text(
        ROOT_README.format(origin_rows="\n".join(origin_rows)),
        encoding="utf-8",
    )
    return selected


def update_manifest_mirrors(manifest_path: Path, selected: list[dict[str, Any]], revision: str) -> int:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    selected_ids = {s["id"] for s in selected}
    updated = 0
    for s in manifest.get("files", []):
        if s["id"] in selected_ids:
            owner, repo = parse_owner_repo(s["repository"])
            encoded_path = "/".join(urllib.parse.quote(seg, safe="") for seg in s["path"].split("/"))
            s["url_mirror"] = (
                f"https://huggingface.co/datasets/{HF_REPO_ID}/resolve/{revision}/{owner}/{repo}/{encoded_path}"
            )
            updated += 1
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return updated


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    ap.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    ap.add_argument("--include-tier-b", action="store_true", help="Also mirror verbatim Tier B (CC-BY-ND-4.0) files")
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--mirror-rev", help="If set, write url_mirror pinned to this HF commit SHA into samples.json")
    args = ap.parse_args()

    selected = stage_mirror(args.manifest, args.output_dir, args.include_tier_b, args.timeout)
    print(f"\nStaged {len(selected)} verified sample files in {args.output_dir}")
    if args.mirror_rev:
        n = update_manifest_mirrors(args.manifest, selected, args.mirror_rev)
        print(f"Updated url_mirror for {n} entries in {args.manifest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
