"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorTargetActivationStatus``."""

from typing import Literal, TypeAlias

AgenticConnectorTargetActivationStatus: TypeAlias = Literal[
    "ACTIVATED",
    "DEACTIVATED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticConnectorTargetActivationStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticConnectorTargetActivationStatus) -> str:
    return value
