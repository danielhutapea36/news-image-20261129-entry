#!/usr/bin/env python3
"""Sunday 29 November 2026's world news, as one picture.

The picture itself, ``entry.png``, lives in this repository: a 1024 by 1024
newspaper page drawn offline while the entry was being built. This script
does nothing more than hand that committed picture to whoever runs it. It
imports only the standard library, never touches the network, never reads
the clock, and never rolls any dice, so the bytes it writes are the same
on every run.

Usage:

    MAKEFUN_OUTPUT_DIR=/tmp/ni29-out python3 main.py
    python3 main.py --out-dir /tmp/ni29-out
    python3 main.py --verify-only

A run that works exits 0 and says where it wrote the picture, how big it
is, and its SHA-256. A run that cannot find a good picture, or cannot
write, says so on stderr and exits 1.
"""

import hashlib
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIDE = 1024
MAX_BYTES = 1 << 20
PICTURE = "entry.png"


def fail(reason):
    sys.stderr.write("error: %s\n" % reason)
    return 1


def read_ihdr(blob):
    """Pull (width, height) out of a PNG's IHDR chunk, or complain."""
    if len(blob) < 33 or blob[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    chunk_len = int.from_bytes(blob[8:12], "big")
    chunk_kind = blob[12:16]
    if chunk_len != 13 or chunk_kind != b"IHDR":
        raise ValueError("first chunk is not a 13-byte IHDR")
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    return width, height


def committed_picture():
    """Load the bundled picture and put it through the gate."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, PICTURE)
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) > MAX_BYTES:
        raise ValueError("%s is %d bytes, over the 1 MiB limit"
                         % (PICTURE, len(blob)))
    width, height = read_ihdr(blob)
    if width != EXPECTED_SIDE or height != EXPECTED_SIDE:
        raise ValueError("%s is %dx%d, expected %dx%d"
                         % (PICTURE, width, height,
                            EXPECTED_SIDE, EXPECTED_SIDE))
    return path, blob


def read_flags(argv):
    """Pick up --out-dir and --verify-only from the command line."""
    out_dir = None
    verify_only = False
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg == "--verify-only":
            verify_only = True
        elif arg == "--out-dir":
            index += 1
            if index >= len(argv):
                raise ValueError("--out-dir needs a directory after it")
            out_dir = argv[index]
        elif arg.startswith("--out-dir="):
            out_dir = arg[len("--out-dir="):]
            if not out_dir:
                raise ValueError("--out-dir needs a non-empty directory")
        elif arg in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        else:
            raise ValueError("unknown argument: %s" % arg)
        index += 1
    return out_dir, verify_only


def pick_folder(flag_dir):
    """Decide where the picture goes: flag, then env var, then /output."""
    if flag_dir:
        return flag_dir
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir is not None:
        if env_dir == "":
            raise ValueError("MAKEFUN_OUTPUT_DIR is set but empty")
        return env_dir
    return "/output"


def run(argv):
    try:
        flag_dir, verify_only = read_flags(argv)
        path, blob = committed_picture()
    except (OSError, ValueError) as exc:
        return fail(str(exc))
    digest = hashlib.sha256(blob).hexdigest()
    if verify_only:
        print("verified %s: %d bytes, sha256=%s"
              % (path, len(blob), digest))
        return 0
    try:
        folder = pick_folder(flag_dir)
        os.makedirs(folder, exist_ok=True)
        destination = os.path.join(folder, PICTURE)
        with open(destination, "wb") as handle:
            handle.write(blob)
        with open(destination, "rb") as handle:
            written = handle.read()
        if written != blob:
            raise ValueError("wrote %s but the bytes differ" % destination)
    except (OSError, ValueError) as exc:
        return fail(str(exc))
    width, height = read_ihdr(blob)
    print("wrote %s: %dx%d, %d bytes, sha256=%s"
          % (destination, width, height, len(blob), digest))
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
