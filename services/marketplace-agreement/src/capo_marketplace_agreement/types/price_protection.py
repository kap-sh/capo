"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#PriceProtection``."""

from typing import Literal, TypeAlias, cast

PriceProtection: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> PriceProtection:
    return cast(PriceProtection, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> PriceProtection:
    return cast(PriceProtection, data)
