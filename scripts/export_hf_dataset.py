#!/usr/bin/env python3
"""Export CC BY 4.0 derived JSON datasets into a Hugging Face Dataset staging directory."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_DIR = ROOT / "data"
DEFAULT_OUTPUT_DIR = ROOT / "build" / "hf-dataset"

EXPORTS = (
    ("catalog", "catalog.json", "entries"),
    ("papers", "papers.json", "papers"),
    ("benchmarks", "benchmarks.json", "tasks"),
    ("datasets", "datasets.json", "datasets"),
)

DATASET_CARD = """---
license: cc-by-4.0
pretty_name: Awesome AECO Dataset
tags:
  - aeco
  - bim
  - openbim
  - ifc
  - construction
  - architecture
configs:
  - config_name: catalog
    default: true
    data_files:
      - split: train
        path: data/catalog.jsonl
  - config_name: papers
    data_files:
      - split: train
        path: data/papers.jsonl
  - config_name: benchmarks
    data_files:
      - split: train
        path: data/benchmarks.jsonl
  - config_name: datasets
    data_files:
      - split: train
        path: data/datasets.jsonl
---

# Awesome AECO Dataset

Derived structured exports from [Awesome AECO](https://github.com/awesome-aeco/Awesome-AECO) ([awesome-aeco.org](https://awesome-aeco.org/)), synced automatically from GitHub Actions. GitHub remains the single source of truth.

## Configurations

| Config | Source | Records | Description |
| --- | --- | ---: | --- |
| `catalog` (default) | `raw/catalog.json` | {catalog_count} | Enriched AECO open-source tools, libraries, and standards resources |
| `papers` | `raw/papers.json` | {papers_count} | AECO research papers linked to open-source implementations and datasets |
| `benchmarks` | `raw/benchmarks.json` | {benchmarks_count} | Canonical AECO benchmark tasks and evaluation leaderboards |
| `datasets` | `raw/datasets.json` | {datasets_count} | Open-licensed AECO/BIM datasets referenced by papers and benchmarks |

## Usage

```python
from datasets import load_dataset

catalog = load_dataset("awesome-aeco/awesome-aeco", "catalog", split="train")
papers = load_dataset("awesome-aeco/awesome-aeco", "papers", split="train")
benchmarks = load_dataset("awesome-aeco/awesome-aeco", "benchmarks", split="train")
datasets = load_dataset("awesome-aeco/awesome-aeco", "datasets", split="train")
```

Raw JSON envelopes (`catalog.json`, `papers.json`, `benchmarks.json`, `datasets.json`) are also preserved under `raw/`.

## License & Attribution

- These derived structured exports are published under **CC BY 4.0** (attribution to **Awesome AECO**, `https://awesome-aeco.org/`).
- The underlying curated list (`readme.md` in `awesome-aeco/Awesome-AECO`) is dedicated to the public domain under **CC0 1.0 Universal**.
- Brand assets and the "Awesome AECO" name/logos are governed by `TRADEMARK.md`.
"""


def write_jsonl(records: list[dict[str, Any]], dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", encoding="utf-8") as fh:
        for row in records:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def export_dataset(data_dir: Path, output_dir: Path) -> dict[str, int]:
    jsonl_dir = output_dir / "data"
    raw_dir = output_dir / "raw"
    jsonl_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)

    counts: dict[str, int] = {}
    for config_name, filename, list_key in EXPORTS:
        src = data_dir / filename
        if not src.exists():
            raise FileNotFoundError(f"Missing source export: {src}")

        payload = json.loads(src.read_text(encoding="utf-8"))
        records = payload.get(list_key)
        if not isinstance(records, list):
            raise ValueError(f"Expected list at '{list_key}' in {src}")

        write_jsonl(records, jsonl_dir / f"{config_name}.jsonl")
        shutil.copy2(src, raw_dir / filename)
        counts[config_name] = len(records)

    readme = DATASET_CARD.format(
        catalog_count=counts["catalog"],
        papers_count=counts["papers"],
        benchmarks_count=counts["benchmarks"],
        datasets_count=counts["datasets"],
    )
    (output_dir / "README.md").write_text(readme, encoding="utf-8")
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    counts = export_dataset(args.data_dir, args.output_dir)
    summary = ", ".join(f"{k}={v}" for k, v in counts.items())
    print(f"Exported Hugging Face dataset to {args.output_dir} ({summary})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
