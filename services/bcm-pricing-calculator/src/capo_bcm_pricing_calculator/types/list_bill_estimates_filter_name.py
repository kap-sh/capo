"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimatesFilterName``."""

from typing import Literal, TypeAlias

ListBillEstimatesFilterName: TypeAlias = Literal[
    "STATUS",
    "NAME",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillEstimatesFilterName) -> str:
    return value
