"""Replay walkthrough.inputs twice (the emulator runs in a subprocess of ./lynx walkthrough)."""
import subprocess
import sys
from pathlib import Path

d = Path(__file__).resolve().parent
root = next(p for p in d.parents if (p / "lynx").exists() and (p / "sdk").exists())
r = subprocess.run([str(root / "lynx"), "walkthrough", d.name, "--runs", "2"])
sys.exit(r.returncode)
