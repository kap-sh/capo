"""Generated from Smithy shape ``com.amazonaws.firehose#ListOfNonEmptyStringsWithoutWhitespace``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.non_empty_string_without_whitespace

ListOfNonEmptyStringsWithoutWhitespace: TypeAlias = list[
    "capo_firehose.types.non_empty_string_without_whitespace.NonEmptyStringWithoutWhitespace"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOfNonEmptyStringsWithoutWhitespace) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ListOfNonEmptyStringsWithoutWhitespace:
    return [item for item in data if item is not None]
