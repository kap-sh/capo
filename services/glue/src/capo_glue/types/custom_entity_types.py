"""Generated from Smithy shape ``com.amazonaws.glue#CustomEntityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.custom_entity_type

CustomEntityTypes: TypeAlias = list[
    "capo_glue.types.custom_entity_type.CustomEntityType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomEntityTypes:
    import capo_glue.types.custom_entity_type

    out: CustomEntityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.custom_entity_type._deserialize_aws_json_1_1(item))
    return out
