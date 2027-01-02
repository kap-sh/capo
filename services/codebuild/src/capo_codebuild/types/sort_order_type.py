"""Generated from Smithy shape ``com.amazonaws.codebuild#SortOrderType``."""

from typing import Literal, TypeAlias

SortOrderType: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortOrderType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SortOrderType) -> str:
    return value
