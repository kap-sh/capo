"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#HttpEndpointEnum``."""

from typing import Literal, TypeAlias

HttpEndpointEnum: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HttpEndpointEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HttpEndpointEnum) -> str:
    return value
