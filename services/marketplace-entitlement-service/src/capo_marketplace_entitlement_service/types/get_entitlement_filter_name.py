"""Generated from Smithy shape ``com.amazonaws.marketplaceentitlementservice#GetEntitlementFilterName``."""

from typing import Literal, TypeAlias

GetEntitlementFilterName: TypeAlias = Literal[
    "CUSTOMER_IDENTIFIER",
    "DIMENSION",
    "CUSTOMER_AWS_ACCOUNT_ID",
    "LICENSE_ARN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetEntitlementFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetEntitlementFilterName) -> str:
    return value
