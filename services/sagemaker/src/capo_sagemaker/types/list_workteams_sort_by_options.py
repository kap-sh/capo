"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListWorkteamsSortByOptions``."""

from typing import Literal, TypeAlias

ListWorkteamsSortByOptions: TypeAlias = Literal[
    "Name",
    "CreateDate",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListWorkteamsSortByOptions) -> str:
    return value
