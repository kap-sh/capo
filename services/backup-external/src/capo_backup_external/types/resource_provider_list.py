"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.resource_provider_list_item

ResourceProviderList: TypeAlias = list[
    "capo_backup_external.types.resource_provider_list_item.ResourceProviderListItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderList) -> list:
    import capo_backup_external.types.resource_provider_list_item

    out: list = []
    for item in value:
        out.append(
            capo_backup_external.types.resource_provider_list_item.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ResourceProviderList:
    import capo_backup_external.types.resource_provider_list_item

    out: ResourceProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.resource_provider_list_item.deserialize_json(
                item
            )
        )
    return out
