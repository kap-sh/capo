"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#ArdErrorCode``."""

from typing import Literal, TypeAlias, cast

"""ARD's error classification (Appendix B). Values are ARD's, uppercase on the wire."""
ArdErrorCode: TypeAlias = Literal[
    "INVALID_ARGUMENT",
    "UNAUTHENTICATED",
    "NOT_FOUND",
    "RATE_LIMIT_EXCEEDED",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: ArdErrorCode) -> str:
    return value


def deserialize_json(data: str) -> ArdErrorCode:
    return cast(ArdErrorCode, data)
