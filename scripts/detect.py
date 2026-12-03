"""Detect exactly one Kraken job type from files at the job repository root."""

import argparse
from pathlib import Path


def detect(root: Path) -> str:
    found = []
    if (root / "requirements.txt").is_file() and (root / "app/main.py").is_file():
        found.append("python")
    if (root / "dbt_project.yml").is_file():
        found.append("dbt")
    if (root / "main.ipynb").is_file():
        found.append("notebook")
    if len(found) != 1:
        names = ", ".join(found) if found else "aucun"
        raise ValueError(f"kraken: {len(found)} type(s) détecté(s) ({names}) — un dépôt doit correspondre à exactement un type")
    return found[0]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        print(detect(args.root))
    except ValueError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
