"""Generated from Smithy shape ``com.amazonaws.kiroadmin#SubscriptionType``."""

from typing import Literal, TypeAlias, cast

"""A Kiro subscription tier, or `CREDIT_POOL` for membership in the credit pool. - `KIRO_PRO` - Kiro Pro - `KIRO_PRO_PLUS` - Kiro Pro+ - `KIRO_POWER` - Kiro Power - `KIRO_PRO_MAX` - Kiro Pro Max - `CREDIT_POOL` - Membership in your account's credit pool, instead of an individual subscription."""
SubscriptionType: TypeAlias = Literal[
    "CREDIT_POOL",
    "KIRO_PRO",
    "KIRO_PRO_PLUS",
    "KIRO_POWER",
    "KIRO_PRO_MAX",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SubscriptionType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> SubscriptionType:
    return cast(SubscriptionType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubscriptionType) -> str:
    return value


def _deserialize_cbor(data: str) -> SubscriptionType:
    return cast(SubscriptionType, data)
