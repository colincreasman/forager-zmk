#!/usr/bin/env python3
"""Exercise the shipped keymap with either L1 thumb held."""

import os
from pathlib import Path
import re
import subprocess
import sys

test_dir = Path(__file__).resolve().parent
repo = test_dir.parents[1]
source = (repo / "boards/shields/forager/forager.keymap").read_text()
layer = re.search(r"layer_one\s*\{.*?bindings\s*=\s*<(.*?)>;", source, re.S)
if not layer:
    sys.exit("Missing L1 bindings")
bindings = re.findall(r"&\w+(?:\s+[\w()|]+)*", re.sub(r"//.*", "", layer[1]))
bindings = [" ".join(binding.split()) for binding in bindings]
expected = {
    0: "&kp N1", 1: "&kp N2", 2: "&kp N3", 3: "&kp N4", 4: "&kp N5",
    5: "&kp N6", 6: "&kp N7", 7: "&kp N8", 8: "&kp N9", 9: "&kp N0",
    15: "&kp LEFT", 16: "&kp DOWN", 17: "&kp UP", 18: "&kp RIGHT",
    20: "&kp EXCL", 21: "&kp AT", 22: "&kp HASH", 23: "&kp DLLR", 24: "&kp PRCNT",
    25: "&kp CARET", 26: "&kp AMPS", 27: "&kp ASTRK", 28: "&kp LPAR", 29: "&kp RPAR",
}
if len(bindings) != 34 or any(
    binding != expected.get(position, "&trans") for position, binding in enumerate(bindings)
):
    sys.exit("L1 must be the number row, vim arrows and shifted-symbol row")

zmk = os.environ.get("ZMK_SRC_DIR")
if not zmk:
    sys.exit("Set ZMK_SRC_DIR to the ZMK app directory")
os.environ.setdefault("ZMK_EXTRA_MODULES", str(repo))
subprocess.run([str(Path(zmk) / "run-test.sh"), str(test_dir)], check=True)
