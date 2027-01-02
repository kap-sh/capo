"""Generated from Smithy shape ``com.amazonaws.glue#AllowedValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.allowed_value

AllowedValues: TypeAlias = list["capo_glue.types.allowed_value.AllowedValue"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AllowedValues:
    import capo_glue.types.allowed_value

    out: AllowedValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.allowed_value._deserialize_aws_json_1_1(item))
    return out
