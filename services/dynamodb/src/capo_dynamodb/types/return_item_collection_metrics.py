"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReturnItemCollectionMetrics``."""

from typing import Literal, TypeAlias

ReturnItemCollectionMetrics: TypeAlias = Literal[
    "SIZE",
    "NONE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReturnItemCollectionMetrics) -> str:
    return value
