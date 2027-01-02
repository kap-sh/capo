"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#TenancyEnum``."""

from typing import Literal, TypeAlias

TenancyEnum: TypeAlias = Literal[
    "default",
    "dedicated",
    "host",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TenancyEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TenancyEnum) -> str:
    return value
