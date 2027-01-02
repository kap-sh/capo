"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubSortBy``."""

from typing import Literal, TypeAlias

HubSortBy: TypeAlias = Literal[
    "HubName",
    "CreationTime",
    "HubStatus",
    "AccountIdOwner",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HubSortBy) -> str:
    return value
