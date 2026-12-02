"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderAgentUpgradeStatus``."""

from typing import Literal, TypeAlias, cast

ResourceProviderAgentUpgradeStatus: TypeAlias = Literal[
    "PENDING",
    "RUNNING",
    "COMPLETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderAgentUpgradeStatus) -> str:
    return value


def deserialize_json(data: str) -> ResourceProviderAgentUpgradeStatus:
    return cast(ResourceProviderAgentUpgradeStatus, data)
