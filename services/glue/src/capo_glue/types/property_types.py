"""Generated from Smithy shape ``com.amazonaws.glue#PropertyTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.property_type

PropertyTypes: TypeAlias = list["capo_glue.types.property_type.PropertyType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PropertyTypes:
    import capo_glue.types.property_type

    out: PropertyTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.property_type._deserialize_aws_json_1_1(item))
    return out
