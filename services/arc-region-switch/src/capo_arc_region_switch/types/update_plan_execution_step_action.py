"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#UpdatePlanExecutionStepAction``."""

from typing import Literal, TypeAlias

UpdatePlanExecutionStepAction: TypeAlias = Literal[
    "switchToUngraceful",
    "skip",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdatePlanExecutionStepAction) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePlanExecutionStepAction) -> str:
    return value
