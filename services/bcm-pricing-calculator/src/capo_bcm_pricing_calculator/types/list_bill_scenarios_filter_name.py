"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillScenariosFilterName``."""

from typing import Literal, TypeAlias

ListBillScenariosFilterName: TypeAlias = Literal[
    "STATUS",
    "NAME",
    "GROUP_SHARING_PREFERENCE",
    "COST_CATEGORY_ARN",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillScenariosFilterName) -> str:
    return value
