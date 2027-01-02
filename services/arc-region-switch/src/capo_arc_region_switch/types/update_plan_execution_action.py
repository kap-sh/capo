"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#UpdatePlanExecutionAction``."""

from typing import Literal, TypeAlias

UpdatePlanExecutionAction: TypeAlias = Literal[
    "switchToGraceful",
    "switchToUngraceful",
    "pause",
    "resume",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdatePlanExecutionAction) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePlanExecutionAction) -> str:
    return value
