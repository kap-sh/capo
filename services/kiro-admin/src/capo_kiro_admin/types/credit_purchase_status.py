"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreditPurchaseStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a credit purchase. - `ACTIVE` - The purchased credits are available to the pool. - `CANCELLED` - The purchase was cancelled."""
CreditPurchaseStatus: TypeAlias = Literal[
    "ACTIVE",
    "CANCELLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreditPurchaseStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> CreditPurchaseStatus:
    return cast(CreditPurchaseStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreditPurchaseStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> CreditPurchaseStatus:
    return cast(CreditPurchaseStatus, data)
