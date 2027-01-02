"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListUsageFilterName``."""

from typing import Literal, TypeAlias

ListUsageFilterName: TypeAlias = Literal[
    "USAGE_ACCOUNT_ID",
    "SERVICE_CODE",
    "USAGE_TYPE",
    "OPERATION",
    "LOCATION",
    "USAGE_GROUP",
    "HISTORICAL_USAGE_ACCOUNT_ID",
    "HISTORICAL_SERVICE_CODE",
    "HISTORICAL_USAGE_TYPE",
    "HISTORICAL_OPERATION",
    "HISTORICAL_LOCATION",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListUsageFilterName) -> str:
    return value
