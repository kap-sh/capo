"""Generated from Smithy shape ``com.amazonaws.networkmanager#RouteState``."""

from typing import Literal, TypeAlias, cast

RouteState: TypeAlias = Literal[
    "ACTIVE",
    "BLACKHOLE",
    "PENDING_DEPLOYMENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteState) -> str:
    return value


def _deserialize_json(data: str) -> RouteState:
    return cast(RouteState, data)
