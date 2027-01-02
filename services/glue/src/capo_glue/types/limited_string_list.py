"""Generated from Smithy shape ``com.amazonaws.glue#LimitedStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.generic_limited_string

LimitedStringList: TypeAlias = list[
    "capo_glue.types.generic_limited_string.GenericLimitedString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LimitedStringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> LimitedStringList:
    return [item for item in data if item is not None]
