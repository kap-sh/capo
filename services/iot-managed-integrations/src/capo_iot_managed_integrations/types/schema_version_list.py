"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#SchemaVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.schema_version_list_item

SchemaVersionList: TypeAlias = list[
    "capo_iot_managed_integrations.types.schema_version_list_item.SchemaVersionListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaVersionList:
    import capo_iot_managed_integrations.types.schema_version_list_item

    out: SchemaVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.schema_version_list_item._deserialize_json(
                item
            )
        )
    return out
