"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewFilterBy``."""

from typing import Literal, TypeAlias

ProductViewFilterBy: TypeAlias = Literal[
    "FullTextSearch",
    "Owner",
    "ProductType",
    "SourceProductId",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductViewFilterBy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProductViewFilterBy) -> str:
    return value
