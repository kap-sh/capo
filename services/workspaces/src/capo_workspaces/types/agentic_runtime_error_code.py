"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticRuntimeErrorCode``."""

from typing import Literal, TypeAlias, cast

AgenticRuntimeErrorCode: TypeAlias = Literal[
    "BOOT",
    "INSTALL",
    "RECONCILE",
    "SELF_UPDATE",
    "ROLLBACK",
    "AGENT_UPDATE_REQUIRED",
    "CREDENTIAL_REFRESH_FAILING",
    "PERMISSION_DENIED",
    "SESSION_CAPACITY_EXHAUSTED",
    "BOOT_TIMED_OUT",
    "RECONCILE_TIMED_OUT",
    "CODING_AGENT_BINARY_MISSING",
    "CODING_AGENT_BINARY_CORRUPT",
    "CREDENTIALS_EXPIRED",
    "CONFIG_APPLY_FAILED",
    "DCV_CHANNEL_UNAVAILABLE",
    "WORKSPACE_NOT_RUNNING",
    "AGENT_UNREACHABLE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticRuntimeErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticRuntimeErrorCode:
    return cast(AgenticRuntimeErrorCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRuntimeErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticRuntimeErrorCode:
    return cast(AgenticRuntimeErrorCode, data)
