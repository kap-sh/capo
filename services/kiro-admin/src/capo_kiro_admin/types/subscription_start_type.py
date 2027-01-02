"""Generated from Smithy shape ``com.amazonaws.kiroadmin#SubscriptionStartType``."""

from typing import Literal, TypeAlias, cast

"""How users of an external identity provider get a Kiro subscription."""
SubscriptionStartType: TypeAlias = Literal[
    "ADMIN",
    "JUST_IN_TIME",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SubscriptionStartType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> SubscriptionStartType:
    return cast(SubscriptionStartType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubscriptionStartType) -> str:
    return value


def _deserialize_cbor(data: str) -> SubscriptionStartType:
    return cast(SubscriptionStartType, data)
