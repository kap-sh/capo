"""Generated from Smithy shape ``com.amazonaws.networkfirewall#SubscriptionStatus``."""

from typing import Literal, TypeAlias

SubscriptionStatus: TypeAlias = Literal[
    "NOT_SUBSCRIBED",
    "SUBSCRIBED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SubscriptionStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubscriptionStatus) -> str:
    return value
