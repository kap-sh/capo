"""Generated from Smithy shape ``com.amazonaws.firehose#ListOfNonEmptyStrings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.non_empty_string

ListOfNonEmptyStrings: TypeAlias = list[
    "capo_firehose.types.non_empty_string.NonEmptyString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOfNonEmptyStrings) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ListOfNonEmptyStrings:
    return [item for item in data if item is not None]
