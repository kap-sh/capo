"""Generated from Smithy shape ``com.amazonaws.workspaces#ImageValidationMode``."""

from typing import Literal, TypeAlias

ImageValidationMode: TypeAlias = Literal[
    "CUSTOMER_MANAGED",
    "SERVICE_MANAGED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageValidationMode) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImageValidationMode) -> str:
    return value
