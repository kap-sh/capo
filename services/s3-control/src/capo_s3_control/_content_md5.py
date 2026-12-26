"""The checksum of operations with ``smithy.api#httpChecksumRequired``."""

from __future__ import annotations

import base64
import hashlib


def set_content_md5(headers: dict[str, str], body: object) -> None:
    """Set ``Content-MD5`` (RFC 1864), unless the caller did.

    A stream cannot be hashed before it is sent, so it goes without.
    """
    if any(key.lower() == "content-md5" for key in headers):
        return
    if body is None:  # an absent payload is an empty one
        body = b""
    if isinstance(body, (bytes, bytearray, memoryview)):
        headers["Content-MD5"] = base64.b64encode(hashlib.md5(body).digest()).decode(
            "ascii"
        )
