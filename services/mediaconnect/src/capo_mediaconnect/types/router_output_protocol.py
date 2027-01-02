"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputProtocol``."""

from typing import Literal, TypeAlias, cast

RouterOutputProtocol: TypeAlias = Literal[
    "RTP",
    "RIST",
    "SRT_CALLER",
    "SRT_LISTENER",
    "RTMP_PUSH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouterOutputProtocol) -> str:
    return value


def _deserialize_json(data: str) -> RouterOutputProtocol:
    return cast(RouterOutputProtocol, data)
