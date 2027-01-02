"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ManagedThingSchemaListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_schema_list_item

ManagedThingSchemaListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.managed_thing_schema_list_item.ManagedThingSchemaListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedThingSchemaListDefinition:
    import capo_iot_managed_integrations.types.managed_thing_schema_list_item

    out: ManagedThingSchemaListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.managed_thing_schema_list_item._deserialize_json(
                item
            )
        )
    return out
