"""Generated from Smithy shape ``com.amazonaws.snowball#ShipmentState``."""

from typing import Literal, TypeAlias

ShipmentState: TypeAlias = Literal[
    "RECEIVED",
    "RETURNED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ShipmentState) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ShipmentState) -> str:
    return value
