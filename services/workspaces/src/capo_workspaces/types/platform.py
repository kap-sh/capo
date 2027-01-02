"""Generated from Smithy shape ``com.amazonaws.workspaces#Platform``."""

from typing import Literal, TypeAlias

Platform: TypeAlias = Literal["WINDOWS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Platform) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Platform) -> str:
    return value
