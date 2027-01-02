"""Generated from Smithy shape ``com.amazonaws.glue#RegistryListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.registry_list_item

RegistryListDefinition: TypeAlias = list[
    "capo_glue.types.registry_list_item.RegistryListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegistryListDefinition:
    import capo_glue.types.registry_list_item

    out: RegistryListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.registry_list_item._deserialize_aws_json_1_1(item))
    return out
