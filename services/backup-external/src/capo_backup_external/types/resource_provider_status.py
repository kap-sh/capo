"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderStatus``."""

from typing import Literal, TypeAlias, cast

ResourceProviderStatus: TypeAlias = Literal[
    "DELETING",
    "DELETION_FAILED",
    "MIGRATING",
    "MIGRATION_FAILED",
    "SYNCING",
    "SYNC_COMPLETED",
    "SYNC_FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderStatus) -> str:
    return value


def deserialize_json(data: str) -> ResourceProviderStatus:
    return cast(ResourceProviderStatus, data)
