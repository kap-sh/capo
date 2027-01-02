"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimatesFilterValues``."""

from typing import TypeAlias

ListBillEstimatesFilterValues: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillEstimatesFilterValues) -> list:
    return list(value)
