"""Generated from Smithy shape ``com.amazonaws.kiroadmin#DeletionMode``."""

from typing import Literal, TypeAlias

"""When access ends after an unsubscribe."""
DeletionMode: TypeAlias = Literal[
    "IMMEDIATE",
    "END_OF_PERIOD",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeletionMode) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletionMode) -> str:
    return value
