"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorTargetActivationStatus``."""

from typing import Literal, TypeAlias, cast

AgenticConnectorTargetActivationStatus: TypeAlias = Literal[
    "ACTIVATED",
    "DEACTIVATED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorTargetActivationStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticConnectorTargetActivationStatus:
    return cast(AgenticConnectorTargetActivationStatus, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorTargetActivationStatus) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticConnectorTargetActivationStatus:
    return cast(AgenticConnectorTargetActivationStatus, data)
