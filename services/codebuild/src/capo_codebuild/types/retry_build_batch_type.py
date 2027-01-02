"""Generated from Smithy shape ``com.amazonaws.codebuild#RetryBuildBatchType``."""

from typing import Literal, TypeAlias

RetryBuildBatchType: TypeAlias = Literal[
    "RETRY_ALL_BUILDS",
    "RETRY_FAILED_BUILDS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RetryBuildBatchType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RetryBuildBatchType) -> str:
    return value
