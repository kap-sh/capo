"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderAgentComplianceStatus``."""

from typing import Literal, TypeAlias, cast

ResourceProviderAgentComplianceStatus: TypeAlias = Literal[
    "NON_COMPLIANT",
    "UP_TO_DATE",
    "UPGRADE_AVAILABLE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderAgentComplianceStatus) -> str:
    return value


def deserialize_json(data: str) -> ResourceProviderAgentComplianceStatus:
    return cast(ResourceProviderAgentComplianceStatus, data)
