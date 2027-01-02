"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DependencyDiscoveryStatus``."""

from typing import Literal, TypeAlias, cast

DependencyDiscoveryStatus: TypeAlias = Literal[
    "ENABLED",
    "INITIALIZING",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DependencyDiscoveryStatus:
    return cast(DependencyDiscoveryStatus, data)
