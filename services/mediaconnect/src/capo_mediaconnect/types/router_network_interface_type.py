"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterNetworkInterfaceType``."""

from typing import Literal, TypeAlias, cast

RouterNetworkInterfaceType: TypeAlias = Literal[
    "PUBLIC",
    "VPC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouterNetworkInterfaceType) -> str:
    return value


def _deserialize_json(data: str) -> RouterNetworkInterfaceType:
    return cast(RouterNetworkInterfaceType, data)
