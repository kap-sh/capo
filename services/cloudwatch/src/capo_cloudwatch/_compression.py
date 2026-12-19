"""Request compression for operations with ``smithy.api#requestCompression``.

Only buffered bodies are compressed: generation refuses an operation that has
the trait and a streaming input.
"""

from __future__ import annotations

import gzip

DEFAULT_MIN_COMPRESSION_SIZE_BYTES = 10240
MAX_MIN_COMPRESSION_SIZE_BYTES = 10485760


def compress_request(
    headers: dict[str, str],
    body: bytes | None,
    *,
    disabled: bool | None,
    min_size: int | None,
) -> bytes | None:
    """Gzip ``body`` and announce it in ``Content-Encoding``.

    Runs after the body is serialized and before anything hashes it: a
    checksum and the SigV4 payload hash must cover the bytes that are sent.
    A body smaller than ``min_size`` goes out as is, since gzip can make a
    small payload longer. ``gzip`` goes after any encoding already in
    ``Content-Encoding``, which lists codings in the order they were applied
    (RFC 9110 section 8.4).
    """
    if min_size is None:
        min_size = DEFAULT_MIN_COMPRESSION_SIZE_BYTES
    elif not 0 <= min_size <= MAX_MIN_COMPRESSION_SIZE_BYTES:
        raise ValueError(
            f"request_min_compression_size_bytes must be between 0 and "
            f"{MAX_MIN_COMPRESSION_SIZE_BYTES}, got {min_size}"
        )
    if disabled or body is None or len(body) < min_size:
        return body
    for key in headers:
        if key.lower() == "content-encoding":
            headers[key] = f"{headers[key]}, gzip"
            break
    else:
        headers["Content-Encoding"] = "gzip"
    # mtime=0 keeps the bytes the same on every attempt of a retried request
    return gzip.compress(body, mtime=0)
