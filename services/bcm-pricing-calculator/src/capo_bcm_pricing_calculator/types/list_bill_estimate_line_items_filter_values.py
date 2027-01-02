"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimateLineItemsFilterValues``."""

from typing import TypeAlias

ListBillEstimateLineItemsFilterValues: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillEstimateLineItemsFilterValues) -> list:
    return list(value)
