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
    0: "&kp EXCL", 1: "&kp AT", 2: "&kp HASH", 3: "&kp DLLR", 4: "&kp PRCNT",
    5: "&kp CARET", 6: "&kp AMPS", 7: "&kp ASTRK", 8: "&kp LPAR", 9: "&kp RPAR",
    15: "&kp LEFT", 16: "&kp DOWN", 17: "&kp UP", 18: "&kp RIGHT",
    20: "&kp N1", 21: "&kp N2", 22: "&kp N3", 23: "&kp N4", 24: "&kp N5",
    25: "&kp N6", 26: "&kp N7", 27: "&kp N8", 28: "&kp N9", 29: "&kp N0",
}
if len(bindings) != 34 or any(
    binding != expected.get(position, "&trans") for position, binding in enumerate(bindings)
):
    sys.exit("L1 must be the shifted-symbol row, vim arrows and number row")

zmk = os.environ.get("ZMK_SRC_DIR")
if not zmk:
    sys.exit("Set ZMK_SRC_DIR to the ZMK app directory")
os.environ.setdefault("ZMK_EXTRA_MODULES", str(repo))
subprocess.run([str(Path(zmk) / "run-test.sh"), str(test_dir)], check=True)
