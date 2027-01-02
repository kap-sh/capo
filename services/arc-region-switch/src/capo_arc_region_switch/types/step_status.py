"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#StepStatus``."""

from typing import Literal, TypeAlias, cast

StepStatus: TypeAlias = Literal[
    "notStarted",
    "running",
    "failed",
    "completed",
    "canceled",
    "skipped",
    "pendingApproval",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> StepStatus:
    return cast(StepStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> StepStatus:
    return cast(StepStatus, data)
