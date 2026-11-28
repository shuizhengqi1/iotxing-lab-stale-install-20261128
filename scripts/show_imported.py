#!/usr/bin/env python3
import hashlib
import importlib
import sys
from pathlib import Path

mod = importlib.import_module("shipping.address")
p = Path(mod.__file__).resolve()
print(f"imported_file={p}")
print(f"imported_sha256={hashlib.sha256(p.read_bytes()).hexdigest()}")
print(f"sys_path0={sys.path[0]}")
src = Path("src/shipping/address.py")
if src.is_file():
    print(f"workspace_source={src.resolve()}")
    print(f"workspace_sha256={hashlib.sha256(src.read_bytes()).hexdigest()}")
