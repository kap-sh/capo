"""Generated from Smithy shape ``com.amazonaws.codecommit#SortByEnum``."""

from typing import Literal, TypeAlias

SortByEnum: TypeAlias = Literal[
    "repositoryName",
    "lastModifiedDate",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortByEnum) -> str:
    return value
