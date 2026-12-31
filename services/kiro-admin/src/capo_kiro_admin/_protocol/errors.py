"""Shared service-error runtime.

Hand-written, not regenerated. Helpers for extracting error metadata
from HTTP error responses.
"""

from __future__ import annotations

from zapros import Response


def parse_error_metadata_json(
    response: Response, data: dict
) -> tuple[str | None, str | None]:
    """Return ``(code, message)`` from a restJson1 error response.

    Code precedence: the ``X-Amzn-Errortype`` response header, then the
    ``__type`` body field, then ``code``. The raw value is normalized by
    dropping a trailing ``:uri`` suffix first, then a ``prefix#``
    namespace — in that order, so a ``#`` inside the uri suffix cannot
    hijack the code. Message comes from ``message`` or ``Message``.
    Missing values yield ``None``.
    """
    code = (
        response.headers.get("X-Amzn-Errortype")
        or data.get("__type")
        or data.get("code")
    )
    if code is not None:
        code = code.split(":", 1)[0].rsplit("#", 1)[-1]
    message = data.get("message") or data.get("Message")
    return code, message


__all__ = [
    "parse_error_metadata_json",
]
