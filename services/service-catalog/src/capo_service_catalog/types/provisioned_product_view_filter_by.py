"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisionedProductViewFilterBy``."""

from typing import Literal, TypeAlias

ProvisionedProductViewFilterBy: TypeAlias = Literal["SearchQuery",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProvisionedProductViewFilterBy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProvisionedProductViewFilterBy) -> str:
    return value
