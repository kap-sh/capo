"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryStatusValue``."""

from typing import Literal, TypeAlias, cast

DiscoveryStatusValue: TypeAlias = Literal[
    "STOPPED",
    "PROVISIONING",
    "RUNNING",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DiscoveryStatusValue) -> str:
    return value


def deserialize_json(data: str) -> DiscoveryStatusValue:
    return cast(DiscoveryStatusValue, data)
