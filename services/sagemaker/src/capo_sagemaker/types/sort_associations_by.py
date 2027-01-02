"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortAssociationsBy``."""

from typing import Literal, TypeAlias

SortAssociationsBy: TypeAlias = Literal[
    "SourceArn",
    "DestinationArn",
    "SourceType",
    "DestinationType",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortAssociationsBy) -> str:
    return value
