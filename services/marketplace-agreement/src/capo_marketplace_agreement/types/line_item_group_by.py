"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#LineItemGroupBy``."""

from typing import Literal, TypeAlias

LineItemGroupBy: TypeAlias = Literal["INVOICE_ID",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LineItemGroupBy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LineItemGroupBy) -> str:
    return value
