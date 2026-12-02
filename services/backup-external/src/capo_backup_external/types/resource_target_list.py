"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_list_item

ResourceTargetList: TypeAlias = list[
    "capo_backup_external.types.resource_target_list_item.ResourceTargetListItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceTargetList) -> list:
    import capo_backup_external.types.resource_target_list_item

    out: list = []
    for item in value:
        out.append(
            capo_backup_external.types.resource_target_list_item.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ResourceTargetList:
    import capo_backup_external.types.resource_target_list_item

    out: ResourceTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.resource_target_list_item.deserialize_json(item)
        )
    return out
