"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DomainProcessingStatusType``."""

from typing import Literal, TypeAlias, cast

DomainProcessingStatusType: TypeAlias = Literal[
    "Creating",
    "Active",
    "Modifying",
    "UpgradingEngineVersion",
    "UpdatingServiceSoftware",
    "Isolated",
    "Deleting",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DomainProcessingStatusType:
    return cast(DomainProcessingStatusType, data)
