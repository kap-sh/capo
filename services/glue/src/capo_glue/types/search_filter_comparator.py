"""Generated from Smithy shape ``com.amazonaws.glue#SearchFilterComparator``."""

from typing import Literal, TypeAlias, cast

SearchFilterComparator: TypeAlias = Literal[
    "EQUALS",
    "GREATER_THAN",
    "GREATER_THAN_OR_EQUALS",
    "LESS_THAN",
    "LESS_THAN_OR_EQUALS",
    "NOT_EXISTS",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SearchFilterComparator) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SearchFilterComparator:
    return cast(SearchFilterComparator, data)
