"""Sleepy owl barista entry: ship the finished illustration to the gate.

The picture was composed for this bounty (tiny owl in an oversized apron,
one eye half-shut, pouring steamed milk into a mug whose foam heart came
out hilariously crooked) and is stored beside this file as entry.png.
The grading sandbox is standard-library only, so this entrypoint does no
image work at run time: it copies the shipped PNG to /output/entry.png.
"""

import os
import shutil
import sys


def source_path():
    # Resolve the shipped image relative to this file, not the cwd, so the
    # grader can invoke main.py from anywhere (python3 -P -s /bot/main.py).
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    src = source_path()
    if not os.path.isfile(src):
        print(f"missing shipped image: {src}", file=sys.stderr)
        return 1
    # The gate reads exactly /output/entry.png (PNG, <=1024x1024, <=1 MiB).
    # Create the directory in case a local run has no /output yet; in the
    # sandbox it already exists and makedirs is a no-op.
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
