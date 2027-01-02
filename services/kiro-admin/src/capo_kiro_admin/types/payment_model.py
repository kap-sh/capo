"""Generated from Smithy shape ``com.amazonaws.kiroadmin#PaymentModel``."""

from typing import Literal, TypeAlias, cast

"""How your account pays, or would pay, for its credit pool. - `POSTPAID` - Usage is billed at the end of the billing cycle. - `PREPAID` - Seats and credits are bought in advance."""
PaymentModel: TypeAlias = Literal[
    "POSTPAID",
    "PREPAID",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> PaymentModel:
    return cast(PaymentModel, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> PaymentModel:
    return cast(PaymentModel, data)
