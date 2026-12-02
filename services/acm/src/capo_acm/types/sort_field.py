"""Generated from Smithy shape ``com.amazonaws.acm#SortField``."""

from typing import Literal, TypeAlias, cast

"""The field search results are sorted by. Values can be added; clients must accept values they do not know."""
SortField: TypeAlias = Literal[
    "NOT_AFTER",
    "NOT_BEFORE",
    "USAGE_COUNT",
    "SUBJECT",
    "HIGHEST_FINDING_SEVERITY",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SortField) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SortField:
    return cast(SortField, data)
