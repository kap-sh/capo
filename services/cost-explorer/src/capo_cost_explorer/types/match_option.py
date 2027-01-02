"""Generated from Smithy shape ``com.amazonaws.costexplorer#MatchOption``."""

from typing import Literal, TypeAlias, cast

MatchOption: TypeAlias = Literal[
    "EQUALS",
    "ABSENT",
    "STARTS_WITH",
    "ENDS_WITH",
    "CONTAINS",
    "CASE_SENSITIVE",
    "CASE_INSENSITIVE",
    "GREATER_THAN_OR_EQUAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MatchOption) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> MatchOption:
    return cast(MatchOption, data)
