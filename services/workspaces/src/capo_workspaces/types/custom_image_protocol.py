"""Generated from Smithy shape ``com.amazonaws.workspaces#CustomImageProtocol``."""

from typing import Literal, TypeAlias

CustomImageProtocol: TypeAlias = Literal[
    "PCOIP",
    "DCV",
    "BYOP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomImageProtocol) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomImageProtocol) -> str:
    return value
