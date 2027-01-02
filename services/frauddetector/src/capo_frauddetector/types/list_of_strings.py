"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfStrings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.string

ListOfStrings: TypeAlias = list["capo_frauddetector.types.string.string"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOfStrings) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ListOfStrings:
    return [item for item in data if item is not None]
