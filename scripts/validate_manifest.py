"""Validate an optional job manifest before a pull request can be merged."""

import argparse
import json
from pathlib import Path

import jsonschema
import yaml

from render_dag import _check_schedule


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("schema", type=Path)
    args = parser.parse_args()
    if not args.manifest.is_file():
        print("Aucun kraken.yml : aucun DAG à planifier")
        return
    manifest = yaml.safe_load(args.manifest.read_text(encoding="utf-8"))
    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    jsonschema.validate(manifest, schema)
    _check_schedule(manifest["schedule"])
    print("kraken.yml valide")


if __name__ == "__main__":
    main()
