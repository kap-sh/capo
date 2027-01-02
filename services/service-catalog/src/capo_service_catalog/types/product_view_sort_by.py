"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewSortBy``."""

from typing import Literal, TypeAlias

ProductViewSortBy: TypeAlias = Literal[
    "Title",
    "VersionCount",
    "CreationDate",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductViewSortBy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProductViewSortBy) -> str:
    return value
