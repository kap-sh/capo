"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#listOfStrings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.string

listOfStrings: TypeAlias = list["capo_iotfleetwise.types.string.string"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: listOfStrings) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> listOfStrings:
    return [item for item in data if item is not None]
