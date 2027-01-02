"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#TaxEstimation``."""

from typing import Literal, TypeAlias

TaxEstimation: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TaxEstimation) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaxEstimation) -> str:
    return value
