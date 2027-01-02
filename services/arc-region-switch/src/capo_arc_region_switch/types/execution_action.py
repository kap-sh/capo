"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#ExecutionAction``."""

from typing import Literal, TypeAlias, cast

ExecutionAction: TypeAlias = Literal[
    "activate",
    "deactivate",
    "postRecovery",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExecutionAction) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ExecutionAction:
    return cast(ExecutionAction, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExecutionAction) -> str:
    return value


def _deserialize_cbor(data: str) -> ExecutionAction:
    return cast(ExecutionAction, data)
