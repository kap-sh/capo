"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryConfigurationStatus``."""

from typing import Literal, TypeAlias, cast

DiscoveryConfigurationStatus: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
    "UPDATING",
]


# --- restJson1 ser/de ---
def serialize_json(value: DiscoveryConfigurationStatus) -> str:
    return value


def deserialize_json(data: str) -> DiscoveryConfigurationStatus:
    return cast(DiscoveryConfigurationStatus, data)
