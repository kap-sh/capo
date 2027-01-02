"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetTagKeyToSyncList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_tag_key_to_sync

ResourceTargetTagKeyToSyncList: TypeAlias = list[
    "capo_backup_external.types.resource_target_tag_key_to_sync.ResourceTargetTagKeyToSync"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetTagKeyToSyncList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ResourceTargetTagKeyToSyncList:
    return [item for item in data if item is not None]
