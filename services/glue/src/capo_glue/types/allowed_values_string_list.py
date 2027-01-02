"""Generated from Smithy shape ``com.amazonaws.glue#AllowedValuesStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.config_value_string

AllowedValuesStringList: TypeAlias = list[
    "capo_glue.types.config_value_string.ConfigValueString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedValuesStringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AllowedValuesStringList:
    return [item for item in data if item is not None]
