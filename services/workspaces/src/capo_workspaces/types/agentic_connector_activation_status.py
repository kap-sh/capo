"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorActivationStatus``."""

from typing import Literal, TypeAlias, cast

AgenticConnectorActivationStatus: TypeAlias = Literal[
    "ACTIVATED",
    "DEACTIVATED",
    "PENDING",
    "PENDING_DELETE",
    "ACTIVATION_ERROR",
    "DEACTIVATION_ERROR",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticConnectorActivationStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AgenticConnectorActivationStatus:
    return cast(AgenticConnectorActivationStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticConnectorActivationStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> AgenticConnectorActivationStatus:
    return cast(AgenticConnectorActivationStatus, data)
