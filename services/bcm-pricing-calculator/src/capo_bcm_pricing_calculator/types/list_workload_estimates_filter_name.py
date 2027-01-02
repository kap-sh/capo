"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListWorkloadEstimatesFilterName``."""

from typing import Literal, TypeAlias

ListWorkloadEstimatesFilterName: TypeAlias = Literal[
    "STATUS",
    "NAME",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListWorkloadEstimatesFilterName) -> str:
    return value
