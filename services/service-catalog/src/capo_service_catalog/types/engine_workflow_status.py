"""Generated from Smithy shape ``com.amazonaws.servicecatalog#EngineWorkflowStatus``."""

from typing import Literal, TypeAlias

EngineWorkflowStatus: TypeAlias = Literal[
    "SUCCEEDED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EngineWorkflowStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EngineWorkflowStatus) -> str:
    return value
