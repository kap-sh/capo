"""Generated from Smithy shape ``com.amazonaws.route53domains#PriceType``."""

from typing import Literal, TypeAlias, cast

PriceType: TypeAlias = Literal[
    "STANDARD",
    "REGISTRY_PREMIUM",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> PriceType:
    return cast(PriceType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> PriceType:
    return cast(PriceType, data)
