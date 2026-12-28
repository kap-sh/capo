"""The hash of a streamed body. The signature needs it before the first byte is sent."""

from __future__ import annotations

import hashlib
from collections.abc import AsyncIterator, Iterator
from typing import Protocol

from capo_cloudsearch_domain._body import Body
from capo_cloudsearch_domain.errors._base import BodyNotReplayableError

_NOT_REOPENED = "the body could not be opened again after it was read for its hash"


class Hasher(Protocol):
    def update(self, data: bytes, /) -> None: ...


def hash_and_reopen(body: Body[Iterator[bytes]], *hashers: Hasher) -> Iterator[bytes]:
    """Read the open stream of ``body`` into ``hashers``, and return a new one to send."""
    for chunk in body:
        for hasher in hashers:
            hasher.update(chunk)
    reopened = body.rebuild()
    if reopened is None:
        raise BodyNotReplayableError(_NOT_REOPENED)
    return reopened[0]


async def ahash_and_reopen(
    body: Body[AsyncIterator[bytes]], *hashers: Hasher
) -> AsyncIterator[bytes]:
    """Async :func:`hash_and_reopen`."""
    async for chunk in body:
        for hasher in hashers:
            hasher.update(chunk)
    reopened = await body.arebuild()
    if reopened is None:
        raise BodyNotReplayableError(_NOT_REOPENED)
    return reopened[0]


def set_payload_hash(
    headers: dict[str, str], body: Body[Iterator[bytes]]
) -> Iterator[bytes]:
    """Set the SHA-256 of ``body``, and return the stream to send."""
    sha256 = hashlib.sha256()
    stream = hash_and_reopen(body, sha256)
    headers["x-amz-content-sha256"] = sha256.hexdigest()
    return stream


async def aset_payload_hash(
    headers: dict[str, str], body: Body[AsyncIterator[bytes]]
) -> AsyncIterator[bytes]:
    """Async :func:`set_payload_hash`."""
    sha256 = hashlib.sha256()
    stream = await ahash_and_reopen(body, sha256)
    headers["x-amz-content-sha256"] = sha256.hexdigest()
    return stream
