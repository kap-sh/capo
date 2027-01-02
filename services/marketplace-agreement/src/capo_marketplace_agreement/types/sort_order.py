"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SortOrder) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SortOrder) -> str:
    return value
