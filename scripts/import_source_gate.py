#!/usr/bin/env python3
"""Fail if the imported shipping.address file does not match the tree at HEAD."""
from __future__ import annotations

import hashlib
import importlib
import os
import sys
from pathlib import Path


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    workspace = Path(os.environ.get("GITHUB_WORKSPACE") or os.getcwd()).resolve()
    src = workspace / "src" / "shipping" / "address.py"
    if not src.is_file():
        print(f"gate: missing workspace source {src}", file=sys.stderr)
        return 1

    mod = importlib.import_module("shipping.address")
    imported = Path(mod.__file__).resolve()
    src_digest = digest(src)
    imported_digest = digest(imported)

    print(f"workspace_source={src}")
    print(f"workspace_sha256={src_digest}")
    print(f"imported_file={imported}")
    print(f"imported_sha256={imported_digest}")
    print(f"sys_path0={sys.path[0]}")

    if imported_digest != src_digest:
        print(
            "gate: imported shipping.address does not match src/shipping/address.py in the workspace.",
            file=sys.stderr,
        )
        print(
            "Reinstall the project from HEAD (pip install --force-reinstall --no-deps .) "
            "or install editable (pip install -e .) in a fresh environment. "
            "Do not reuse a virtualenv that was installed from an older SHA.",
            file=sys.stderr,
        )
        return 1

    print("gate: imported shipping.address matches workspace source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
