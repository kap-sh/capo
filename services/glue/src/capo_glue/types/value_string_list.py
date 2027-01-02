"""Generated from Smithy shape ``com.amazonaws.glue#ValueStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.value_string

ValueStringList: TypeAlias = list["capo_glue.types.value_string.ValueString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ValueStringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ValueStringList:
    return [item for item in data if item is not None]
