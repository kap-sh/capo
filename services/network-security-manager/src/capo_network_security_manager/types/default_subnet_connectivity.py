"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#DefaultSubnetConnectivity``."""

from typing import Literal, TypeAlias, cast

DefaultSubnetConnectivity: TypeAlias = Literal[
    "flexible",
    "bidirectional",
    "outbound-only",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultSubnetConnectivity) -> str:
    return value


def _deserialize_json(data: str) -> DefaultSubnetConnectivity:
    return cast(DefaultSubnetConnectivity, data)
