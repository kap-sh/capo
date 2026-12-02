"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseRouteType``."""

from typing import Literal, TypeAlias, cast

SseRouteType: TypeAlias = Literal[
    "SNAT",
    "DEFAULT",
]


# --- restJson1 ser/de ---
def serialize_json(value: SseRouteType) -> str:
    return value


def deserialize_json(data: str) -> SseRouteType:
    return cast(SseRouteType, data)
