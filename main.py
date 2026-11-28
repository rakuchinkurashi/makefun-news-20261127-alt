#!/usr/bin/env python3
"""Copy the entry image (news.png) to the output location.

Deterministic: the program reads only the bundled news.png, uses no
network, no randomness and no timestamps, so repeated runs always
produce a byte-identical /output/entry.png.
"""

import hashlib
import os
import sys

SOURCE_NAME = "news.png"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"
CHUNK_SIZE = 65536


def sha256_of(path: str) -> str:
    """Hex SHA-256 digest of a file, read in fixed-size chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_path() -> str:
    """Absolute path of the image bundled next to this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), SOURCE_NAME)


def output_path() -> str:
    """Destination path, overridable via MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, OUTPUT_NAME)


def main() -> int:
    src = source_path()
    if not os.path.isfile(src):
        print(f"error: source image not found: {src}", file=sys.stderr)
        return 1

    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)

    expected_size = os.path.getsize(src)
    expected_digest = sha256_of(src)

    # Stream the copy in fixed-size chunks so the result does not
    # depend on platform copy helpers.
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        for chunk in iter(lambda: fin.read(CHUNK_SIZE), b""):
            fout.write(chunk)

    actual_size = os.path.getsize(dst)
    actual_digest = sha256_of(dst)
    if actual_size != expected_size or actual_digest != expected_digest:
        print(
            "error: copy verification failed "
            f"(size {actual_size} vs {expected_size}, "
            f"sha256 {actual_digest} vs {expected_digest})",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {dst} ({actual_size} bytes, sha256 {actual_digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
