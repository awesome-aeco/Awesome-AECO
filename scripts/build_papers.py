#!/usr/bin/env python3
"""Validate data/papers/*.json and compile static papers.json, benchmarks.json, and datasets.json."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PAPERS_DIR = ROOT / "data" / "papers"
DEFAULT_CATALOG_PATH = ROOT / "data" / "catalog.json"
DEFAULT_DATA_DIR = ROOT / "data"

DISALLOWED_LICENSE_TOKENS = ("-NC", "NONCOMMERCIAL", "NON-COMMERCIAL", "PROPRIETARY", "NOASSERTION")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_tables(
    papers: list[dict[str, Any]],
    implementations: list[dict[str, Any]],
    datasets: list[dict[str, Any]],
    tasks: list[dict[str, Any]],
    evaluations: list[dict[str, Any]],
    catalog_entries: dict[str, dict[str, Any]],
) -> list[str]:
    errors: list[str] = []

    paper_ids = {p["paper_id"] for p in papers}
    impl_ids = {i["impl_id"] for i in implementations}
    dataset_ids = {d["dataset_id"] for d in datasets}
    task_ids = {t["task_id"] for t in tasks}

    for ds in datasets:
        lic = (ds.get("license_spdx") or "").upper()
        if not lic or any(tok in lic for tok in DISALLOWED_LICENSE_TOKENS):
            errors.append(
                f"dataset '{ds.get('dataset_id')}' has disallowed or missing license_spdx: {ds.get('license_spdx')!r}"
            )

    for p in papers:
        pid = p.get("paper_id")
        if not (p.get("doi") or p.get("arxiv_id") or p.get("openalex_id")):
            errors.append(f"paper '{pid}' must provide at least one of doi, arxiv_id, or openalex_id")
        if not p.get("summary_1s"):
            errors.append(f"paper '{pid}' is missing summary_1s")
        for tid in p.get("task_ids", []):
            if tid not in task_ids:
                errors.append(f"paper '{pid}' references unknown task_id '{tid}'")
        for did in p.get("dataset_ids", []):
            if did not in dataset_ids:
                errors.append(f"paper '{pid}' references unknown dataset_id '{did}'")
        for tool_id in p.get("tool_ids", []):
            if catalog_entries and tool_id not in catalog_entries:
                errors.append(f"paper '{pid}' references unknown catalog tool_id '{tool_id}'")

    for impl in implementations:
        if impl.get("paper_id") not in paper_ids:
            errors.append(f"implementation '{impl.get('impl_id')}' references unknown paper_id '{impl.get('paper_id')}'")
        tool_id = impl.get("tool_id")
        if tool_id and catalog_entries and tool_id not in catalog_entries:
            errors.append(f"implementation '{impl.get('impl_id')}' references unknown tool_id '{tool_id}'")

    for ev in evaluations:
        eid = ev.get("eval_id")
        if ev.get("paper_id") not in paper_ids:
            errors.append(f"evaluation '{eid}' references unknown paper_id '{ev.get('paper_id')}'")
        if ev.get("impl_id") and ev.get("impl_id") not in impl_ids:
            errors.append(f"evaluation '{eid}' references unknown impl_id '{ev.get('impl_id')}'")
        if ev.get("task_id") not in task_ids:
            errors.append(f"evaluation '{eid}' references unknown task_id '{ev.get('task_id')}'")
        if ev.get("dataset_id") not in dataset_ids:
            errors.append(f"evaluation '{eid}' references unknown dataset_id '{ev.get('dataset_id')}'")
        if ev.get("verification_tier") not in {"author_reported", "reproduced", "container_verified"}:
            errors.append(f"evaluation '{eid}' has invalid verification_tier '{ev.get('verification_tier')}'")

    return errors


def compute_trending_score(paper: dict[str, Any], linked_impls: list[dict[str, Any]], catalog_entries: dict[str, dict[str, Any]]) -> float:
    max_delta = 0
    max_stars = 0
    for impl in linked_impls:
        tid = impl.get("tool_id")
        if tid and tid in catalog_entries:
            gh = catalog_entries[tid].get("github") or {}
            delta = gh.get("stars_delta") or 0
            stars = gh.get("stars") or 0
            if delta > max_delta:
                max_delta = delta
            if stars > max_stars:
                max_stars = stars
    year = paper.get("year") or 2020
    recency_bonus = max(0, year - 2020) * 2.0
    return round(max_delta * 10.0 + min(max_stars, 5000) * 0.01 + recency_bonus, 3)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and build papers/benchmarks/datasets JSON feeds.")
    parser.add_argument("--papers-dir", type=Path, default=DEFAULT_PAPERS_DIR)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG_PATH)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--check", action="store_true", help="Validate only without writing output feeds")
    args = parser.parse_args()

    papers = load_json(args.papers_dir / "papers.json")
    implementations = load_json(args.papers_dir / "implementations.json")
    datasets = load_json(args.papers_dir / "datasets.json")
    tasks = load_json(args.papers_dir / "tasks.json")
    evaluations = load_json(args.papers_dir / "evaluations.json")

    catalog_entries: dict[str, dict[str, Any]] = {}
    if args.catalog.exists():
        catalog_data = load_json(args.catalog)
        catalog_entries = {e["id"]: e for e in catalog_data.get("entries", []) if "id" in e}

    errors = validate_tables(papers, implementations, datasets, tasks, evaluations, catalog_entries)
    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1

    if args.check:
        print(
            f"Validated {len(papers)} papers, {len(implementations)} implementations, "
            f"{len(datasets)} datasets, {len(tasks)} tasks, {len(evaluations)} evaluations."
        )
        return 0

    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    impl_by_paper: dict[str, list[dict[str, Any]]] = {}
    for impl in implementations:
        enriched_impl = dict(impl)
        tid = impl.get("tool_id")
        if tid and tid in catalog_entries:
            gh = catalog_entries[tid].get("github") or {}
            enriched_impl["stars"] = gh.get("stars")
            enriched_impl["stars_delta"] = gh.get("stars_delta")
        impl_by_paper.setdefault(impl["paper_id"], []).append(enriched_impl)

    eval_by_paper: dict[str, list[dict[str, Any]]] = {}
    for ev in evaluations:
        eval_by_paper.setdefault(ev["paper_id"], []).append(ev)

    compiled_papers: list[dict[str, Any]] = []
    for p in papers:
        pid = p["paper_id"]
        linked_impls = impl_by_paper.get(pid, [])
        compiled_papers.append(
            {
                **p,
                "implementations": linked_impls,
                "evaluations": eval_by_paper.get(pid, []),
                "trending_score": compute_trending_score(p, linked_impls, catalog_entries),
            }
        )
    compiled_papers.sort(key=lambda x: (-x["trending_score"], -(x.get("year") or 0), x["paper_id"]))

    papers_by_id = {p["paper_id"]: p for p in papers}
    compiled_tasks: list[dict[str, Any]] = []
    for t in tasks:
        tid = t["task_id"]
        task_evals = [
            {
                **ev,
                "paper_title": papers_by_id[ev["paper_id"]]["title"],
                "paper_doi": papers_by_id[ev["paper_id"]].get("doi"),
                "paper_arxiv_id": papers_by_id[ev["paper_id"]].get("arxiv_id"),
            }
            for ev in evaluations
            if ev["task_id"] == tid
        ]
        reverse = t.get("metric_direction", "max") == "max"
        task_evals.sort(
            key=lambda e: (e["metric_value"] is not None, e["metric_value"] if e["metric_value"] is not None else 0),
            reverse=reverse,
        )
        compiled_tasks.append({**t, "evaluations": task_evals})

    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "papers.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "generated_at": generated_at,
                "license": "CC0-1.0",
                "count": len(compiled_papers),
                "papers": compiled_papers,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    (args.out_dir / "benchmarks.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "generated_at": generated_at,
                "license": "CC0-1.0",
                "count": len(compiled_tasks),
                "tasks": compiled_tasks,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    (args.out_dir / "datasets.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "generated_at": generated_at,
                "license": "CC0-1.0",
                "count": len(datasets),
                "datasets": datasets,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    print(
        f"Built papers.json ({len(compiled_papers)}), benchmarks.json ({len(compiled_tasks)}), "
        f"datasets.json ({len(datasets)})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
