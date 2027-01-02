"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#EntityDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.entity_description

EntityDescriptions: TypeAlias = list[
    "capo_iotthingsgraph.types.entity_description.EntityDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntityDescriptions:
    import capo_iotthingsgraph.types.entity_description

    out: EntityDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotthingsgraph.types.entity_description._deserialize_aws_json_1_1(item)
        )
    return out
