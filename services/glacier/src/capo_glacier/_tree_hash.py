"""The hashes Glacier wants with every upload."""

from __future__ import annotations

import hashlib
from collections.abc import AsyncIterator, Iterator

from capo_glacier._body import Body
from capo_glacier._payload_hash import ahash_and_reopen, hash_and_reopen

_CHUNK_SIZE = 1024 * 1024


class TreeHasher:
    """The SHA-256 tree hash: every 1 MiB chunk is hashed, then every pair of hashes, until
    one is left. A hash without a partner moves up as it is."""

    def __init__(self) -> None:
        self._hashes: list[bytes] = []
        self._chunk = hashlib.sha256()
        self._room = _CHUNK_SIZE

    def update(self, data: bytes, /) -> None:
        view = memoryview(data)
        while view:
            if not self._room:
                self._hashes.append(self._chunk.digest())
                self._chunk, self._room = hashlib.sha256(), _CHUNK_SIZE
            part, view = view[: self._room], view[self._room :]
            self._chunk.update(part)
            self._room -= len(part)

    def hexdigest(self) -> str:
        # an empty body has one chunk, an empty one
        hashes = [*self._hashes, self._chunk.digest()]
        while len(hashes) > 1:
            pairs = [hashes[i : i + 2] for i in range(0, len(hashes), 2)]
            hashes = [
                hashlib.sha256(b"".join(pair)).digest() if len(pair) == 2 else pair[0]
                for pair in pairs
            ]
        return hashes[0].hex()


def set_hashes(headers: dict[str, str], body: bytes) -> None:
    """Set the tree hash of the body, unless the caller did, and the hash of the whole body,
    which the signature uses too."""
    sha256, tree = hashlib.sha256(body), TreeHasher()
    tree.update(body)
    _set(headers, sha256.hexdigest(), tree)


def set_stream_hashes(
    headers: dict[str, str], body: Body[Iterator[bytes]]
) -> Iterator[bytes]:
    """:func:`set_hashes` for a stream. Reads it once, and returns a new one to send."""
    sha256, tree = hashlib.sha256(), TreeHasher()
    stream = hash_and_reopen(body, sha256, tree)
    _set(headers, sha256.hexdigest(), tree)
    return stream


async def aset_stream_hashes(
    headers: dict[str, str], body: Body[AsyncIterator[bytes]]
) -> AsyncIterator[bytes]:
    """Async :func:`set_stream_hashes`."""
    sha256, tree = hashlib.sha256(), TreeHasher()
    stream = await ahash_and_reopen(body, sha256, tree)
    _set(headers, sha256.hexdigest(), tree)
    return stream


def _set(headers: dict[str, str], sha256: str, tree: TreeHasher) -> None:
    headers["x-amz-content-sha256"] = sha256
    headers.setdefault("x-amz-sha256-tree-hash", tree.hexdigest())
