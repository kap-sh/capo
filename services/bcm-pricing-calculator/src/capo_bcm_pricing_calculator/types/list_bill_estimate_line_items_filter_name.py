"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimateLineItemsFilterName``."""

from typing import Literal, TypeAlias

ListBillEstimateLineItemsFilterName: TypeAlias = Literal[
    "USAGE_ACCOUNT_ID",
    "SERVICE_CODE",
    "USAGE_TYPE",
    "OPERATION",
    "LOCATION",
    "LINE_ITEM_TYPE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillEstimateLineItemsFilterName) -> str:
    return value
