"""Generated from Smithy shape ``com.amazonaws.directconnect#RequestBillingMode``."""

from typing import Literal, TypeAlias

RequestBillingMode: TypeAlias = Literal[
    "PayAsYouGo",
    "FlatRateTier1",
    "FlatRateTier2",
    "FlatRateTier3",
    "FlatRateTier4",
    "FlatRateTier5",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RequestBillingMode) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RequestBillingMode) -> str:
    return value
