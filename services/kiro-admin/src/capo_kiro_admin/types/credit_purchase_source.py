"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreditPurchaseSource``."""

from typing import Literal, TypeAlias, cast

"""How a credit purchase was made. - `MANUAL` - An administrator bought the credits."""
CreditPurchaseSource: TypeAlias = Literal["MANUAL",]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> CreditPurchaseSource:
    return cast(CreditPurchaseSource, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> CreditPurchaseSource:
    return cast(CreditPurchaseSource, data)
