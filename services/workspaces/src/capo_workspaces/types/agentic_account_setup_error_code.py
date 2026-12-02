"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticAccountSetupErrorCode``."""

from typing import Literal, TypeAlias, cast

AgenticAccountSetupErrorCode: TypeAlias = Literal[
    "INFERENCE_PROVIDER_ACCESS_DENIED",
    "GATEWAY_FAILED",
    "ROLE_NOT_ASSUMABLE",
    "INSUFFICIENT_CAPACITY",
    "UNKNOWN",
    "INTERNAL_ERROR",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticAccountSetupErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AgenticAccountSetupErrorCode:
    return cast(AgenticAccountSetupErrorCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticAccountSetupErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticAccountSetupErrorCode:
    return cast(AgenticAccountSetupErrorCode, data)
