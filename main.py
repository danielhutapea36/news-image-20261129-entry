#!/usr/bin/env python3
"""World news for Sunday 29 November 2026, in a single picture.

This repository holds the picture, ``entry.png`` — a 1024 by 1024
newspaper page drawn offline while the entry was built — and this script
is the whole program: it copies that picture to the output folder. The
competition's own starter calls this "the simplest program", and simple
is the point. The grader runs it with nothing installed beyond the
standard library, so it imports only ``hashlib``, ``os`` and ``sys``;
it makes no network call, reads no clock and rolls no dice, so every
run writes exactly the same bytes.

    MAKEFUN_OUTPUT_DIR=/tmp/ni29-out python3 main.py
    python3 main.py --out-dir /tmp/ni29-out
    python3 main.py --verify-only

A good run exits 0 and reports the destination, the size and the
SHA-256. A bad picture, a missing file or an unwritable folder is
reported on stderr and the run exits 1.
"""

import hashlib
import os
import sys

MAGIC = b"\x89PNG\r\n\x1a\n"
SIDE = 1024
BYTE_LIMIT = 1 << 20
FILE_NAME = "entry.png"
DEFAULT_FOLDER = "/output"


def complain(text):
    """Report a failure on stderr and return the failing exit code."""
    sys.stderr.write("error: %s\n" % text)
    return 1


def dimensions(blob):
    """Return a PNG blob's (width, height), or raise ValueError."""
    if len(blob) < 45 or blob[:8] != MAGIC:
        raise ValueError("not a PNG file")
    if int.from_bytes(blob[8:12], "big") != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    if blob[12:16] != b"IHDR":
        raise ValueError("first chunk is not IHDR")
    if blob[-12:-8] != b"\x00\x00\x00\x00" or blob[-8:-4] != b"IEND":
        raise ValueError("PNG does not end with an IEND chunk")
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    return width, height


def load_bundled_picture():
    """Read entry.png from beside this script and gate it."""
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, FILE_NAME)
    with open(path, "rb") as stream:
        blob = stream.read()
    if len(blob) > BYTE_LIMIT:
        raise ValueError("%s is %d bytes, over the 1 MiB limit"
                         % (FILE_NAME, len(blob)))
    width, height = dimensions(blob)
    if (width, height) != (SIDE, SIDE):
        raise ValueError("%s is %dx%d, expected %dx%d"
                         % (FILE_NAME, width, height, SIDE, SIDE))
    return path, blob


def parse_command_line(argv):
    """Return (out_dir, verify_only) from --out-dir / --verify-only."""
    out_dir = None
    verify_only = False
    position = 0
    while position < len(argv):
        arg = argv[position]
        if arg == "--verify-only":
            verify_only = True
        elif arg == "--out-dir":
            position += 1
            if position >= len(argv):
                raise ValueError("--out-dir needs a directory after it")
            out_dir = argv[position]
        elif arg.startswith("--out-dir="):
            out_dir = arg.split("=", 1)[1]
            if out_dir == "":
                raise ValueError("--out-dir needs a non-empty directory")
        elif arg in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        else:
            raise ValueError("unknown argument: %s" % arg)
        position += 1
    return out_dir, verify_only


def output_folder(flag_dir):
    """Where the picture goes: the flag, the env var, or /output."""
    if flag_dir:
        return flag_dir
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value is not None:
        if env_value == "":
            raise ValueError("MAKEFUN_OUTPUT_DIR is set but empty")
        return env_value
    return DEFAULT_FOLDER


def main(argv):
    try:
        flag_dir, verify_only = parse_command_line(argv)
        path, blob = load_bundled_picture()
    except (OSError, ValueError) as problem:
        return complain(str(problem))
    digest = hashlib.sha256(blob).hexdigest()
    if verify_only:
        print("verified %s: %d bytes, sha256=%s" % (path, len(blob), digest))
        return 0
    try:
        folder = output_folder(flag_dir)
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, FILE_NAME)
        with open(target, "wb") as stream:
            stream.write(blob)
        with open(target, "rb") as stream:
            if stream.read() != blob:
                raise ValueError("wrote %s but the bytes differ" % target)
    except (OSError, ValueError) as problem:
        return complain(str(problem))
    width, height = dimensions(blob)
    print("wrote %s: %dx%d, %d bytes, sha256=%s"
          % (target, width, height, len(blob), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
