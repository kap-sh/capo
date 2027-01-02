"""Generated from Smithy shape ``com.amazonaws.codepipeline#StageExecutionStatus``."""

from typing import Literal, TypeAlias, cast

StageExecutionStatus: TypeAlias = Literal[
    "Cancelled",
    "InProgress",
    "Failed",
    "Stopped",
    "Stopping",
    "Succeeded",
    "Skipped",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> StageExecutionStatus:
    return cast(StageExecutionStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> StageExecutionStatus:
    return cast(StageExecutionStatus, data)
