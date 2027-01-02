"""Generated from Smithy shape ``com.amazonaws.servicecatalog#PortfolioShareType``."""

from typing import Literal, TypeAlias

PortfolioShareType: TypeAlias = Literal[
    "IMPORTED",
    "AWS_SERVICECATALOG",
    "AWS_ORGANIZATIONS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PortfolioShareType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PortfolioShareType) -> str:
    return value
