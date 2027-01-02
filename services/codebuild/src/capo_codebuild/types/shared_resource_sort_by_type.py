"""Generated from Smithy shape ``com.amazonaws.codebuild#SharedResourceSortByType``."""

from typing import Literal, TypeAlias

SharedResourceSortByType: TypeAlias = Literal[
    "ARN",
    "MODIFIED_TIME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SharedResourceSortByType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SharedResourceSortByType) -> str:
    return value
