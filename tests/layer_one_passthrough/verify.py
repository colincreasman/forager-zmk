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
    1: "&kp N1", 2: "&kp N2", 3: "&kp N3",
    11: "&hmd LCTRL N4", 12: "&hmd LALT N5", 13: "&hml LGUI N6",
    21: "&kp N7", 22: "&kp N8", 23: "&kp N9", 24: "&kp N0",
    7: "&kp UP", 16: "&kp LEFT", 17: "&kp DOWN", 18: "&kp RIGHT",
}
if len(bindings) != 34 or any(
    binding != expected.get(position, "&trans") for position, binding in enumerate(bindings)
):
    sys.exit("L1 must change only the numpad and arrow T")

zmk = os.environ.get("ZMK_SRC_DIR")
if not zmk:
    sys.exit("Set ZMK_SRC_DIR to the ZMK app directory")
os.environ.setdefault("ZMK_EXTRA_MODULES", str(repo))
subprocess.run([str(Path(zmk) / "run-test.sh"), str(test_dir)], check=True)
