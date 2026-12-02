"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticAccountSetupStatus``."""

from typing import Literal, TypeAlias, cast

AgenticAccountSetupStatus: TypeAlias = Literal[
    "NOT_SET_UP",
    "SETTING_UP",
    "READY",
    "SETUP_FAILED",
    "FAILED",
    "UPDATING",
    "UPDATE_FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticAccountSetupStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticAccountSetupStatus:
    return cast(AgenticAccountSetupStatus, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticAccountSetupStatus) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticAccountSetupStatus:
    return cast(AgenticAccountSetupStatus, data)
