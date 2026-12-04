"""Read-only developer entry point for Catalog P0 validation."""

from __future__ import annotations

import argparse
from dataclasses import asdict, replace
import json
from pathlib import Path
import sys

# Support direct execution from any working directory without installing a package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.contracts.catalog import Diagnostic
from src.pipeline.catalog_validate import validate_catalog


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Catalog directory containing catalog.json")
    parser.add_argument("--selection", type=Path, help="Explicit Selection JSON file")
    parser.add_argument("--format", choices=("json",), default="json")
    args = parser.parse_args(argv)

    selection = None
    selection_error = None
    if args.selection is not None:
        try:
            selection = json.loads(args.selection.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as exc:
            selection_error = Diagnostic(
                code=("SELECTION_JSON_INVALID" if isinstance(exc, ValueError)
                      else "SELECTION_UNREADABLE"),
                severity="error",
                phase="selection",
                message=f"Cannot read Selection: {exc}",
                file=str(args.selection),
                fix_hint="pick_file",
            )
        # Explicit JSON null is invalid input, rather than an absent Selection.
        if selection is None and selection_error is None:
            selection_error = Diagnostic(
                code="FIELD_TYPE", severity="error", phase="selection",
                message="Selection must be a JSON object.", file=str(args.selection),
            )

    result = validate_catalog(args.root, selection)
    if selection_error is not None:
        result = replace(
            result,
            phases={**result.phases, "selection": "failed"},
            diagnostics=(*result.diagnostics, selection_error),
            selection=None,
        )
    print(json.dumps(asdict(result), ensure_ascii=True, indent=2, allow_nan=False))
    return 1 if result.has_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
