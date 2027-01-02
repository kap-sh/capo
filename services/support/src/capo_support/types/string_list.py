"""Generated from Smithy shape ``com.amazonaws.support#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.string

StringList: TypeAlias = list["capo_support.types.string.String | None"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> StringList:
    return list(data)
