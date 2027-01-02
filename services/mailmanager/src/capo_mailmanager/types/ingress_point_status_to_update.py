"""Generated from Smithy shape ``com.amazonaws.mailmanager#IngressPointStatusToUpdate``."""

from typing import Literal, TypeAlias

IngressPointStatusToUpdate: TypeAlias = Literal[
    "ACTIVE",
    "CLOSED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IngressPointStatusToUpdate) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IngressPointStatusToUpdate) -> str:
    return value
