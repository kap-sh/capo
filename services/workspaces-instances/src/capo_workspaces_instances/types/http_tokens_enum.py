"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#HttpTokensEnum``."""

from typing import Literal, TypeAlias

HttpTokensEnum: TypeAlias = Literal[
    "optional",
    "required",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: HttpTokensEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: HttpTokensEnum) -> str:
    return value
