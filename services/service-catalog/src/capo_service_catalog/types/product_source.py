"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductSource``."""

from typing import Literal, TypeAlias

ProductSource: TypeAlias = Literal["ACCOUNT",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductSource) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProductSource) -> str:
    return value
