"""Generated from Smithy shape ``com.amazonaws.firehose#DatabaseSurrogateKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.non_empty_string_without_whitespace

DatabaseSurrogateKeyList: TypeAlias = list[
    "capo_firehose.types.non_empty_string_without_whitespace.NonEmptyStringWithoutWhitespace"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatabaseSurrogateKeyList) -> list:
    return list(value)
