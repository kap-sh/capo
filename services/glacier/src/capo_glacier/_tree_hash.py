"""The hashes Glacier wants with every upload."""

from __future__ import annotations

import hashlib

_CHUNK_SIZE = 1024 * 1024


def tree_hash(body: bytes) -> str:
    """The SHA-256 tree hash of ``body``: every 1 MiB chunk is hashed, then every pair of
    hashes, until one is left. A hash without a partner moves up as it is."""
    view = memoryview(body)
    # an empty body has one chunk, an empty one
    starts = range(0, len(view) or 1, _CHUNK_SIZE)
    hashes = [
        hashlib.sha256(view[start : start + _CHUNK_SIZE]).digest() for start in starts
    ]
    while len(hashes) > 1:
        pairs = [hashes[i : i + 2] for i in range(0, len(hashes), 2)]
        hashes = [
            hashlib.sha256(b"".join(pair)).digest() if len(pair) == 2 else pair[0]
            for pair in pairs
        ]
    return hashes[0].hex()


def set_tree_hash(headers: dict[str, str], body: object) -> None:
    """Set the tree hash of the body, unless the caller did, and the hash of the whole body,
    which the signature uses too.

    A stream cannot be hashed before it is sent, so it goes without.
    """
    if not isinstance(body, bytes):
        return
    headers["x-amz-content-sha256"] = hashlib.sha256(body).hexdigest()
    if "x-amz-sha256-tree-hash" not in headers:
        headers["x-amz-sha256-tree-hash"] = tree_hash(body)
