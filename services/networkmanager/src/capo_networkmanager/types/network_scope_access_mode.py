"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopeAccessMode``."""

from typing import Literal, TypeAlias, cast

NetworkScopeAccessMode: TypeAlias = Literal[
    "ACCOUNTS",
    "ORGANIZATIONS",
]


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopeAccessMode) -> str:
    return value


def deserialize_json(data: str) -> NetworkScopeAccessMode:
    return cast(NetworkScopeAccessMode, data)
