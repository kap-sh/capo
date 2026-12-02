"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteCidrMatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string

SseConnectRouteCidrMatchList: TypeAlias = list[
    "capo_networkmanager.types.constrained_string.ConstrainedString"
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRouteCidrMatchList) -> list:
    return list(value)


def deserialize_json(data: list) -> SseConnectRouteCidrMatchList:
    return [item for item in data if item is not None]
