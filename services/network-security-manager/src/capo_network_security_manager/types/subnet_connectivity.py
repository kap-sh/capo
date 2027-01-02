"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#SubnetConnectivity``."""

from typing import Literal, TypeAlias, cast

SubnetConnectivity: TypeAlias = Literal[
    "flexible",
    "bidirectional",
    "outbound-only",
    "exclude",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetConnectivity) -> str:
    return value


def _deserialize_json(data: str) -> SubnetConnectivity:
    return cast(SubnetConnectivity, data)
