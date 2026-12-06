"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopePrincipalState``."""

from typing import Literal, TypeAlias, cast

NetworkScopePrincipalState: TypeAlias = Literal[
    "ASSOCIATING",
    "ASSOCIATED",
    "FAILED",
    "DISASSOCIATING",
    "DISASSOCIATED",
    "INACTIVE",
]


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopePrincipalState) -> str:
    return value


def deserialize_json(data: str) -> NetworkScopePrincipalState:
    return cast(NetworkScopePrincipalState, data)
