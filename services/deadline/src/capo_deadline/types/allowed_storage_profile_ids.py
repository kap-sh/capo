"""Generated from Smithy shape ``com.amazonaws.deadline#AllowedStorageProfileIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.storage_profile_id

AllowedStorageProfileIds: TypeAlias = list[
    "capo_deadline.types.storage_profile_id.StorageProfileId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedStorageProfileIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedStorageProfileIds:
    return [item for item in data if item is not None]
