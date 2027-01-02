"""Generated from Smithy shape ``com.amazonaws.budgets#HealthStatusReason``."""

from typing import Literal, TypeAlias, cast

HealthStatusReason: TypeAlias = Literal[
    "BILLING_VIEW_NO_ACCESS",
    "BILLING_VIEW_UNHEALTHY",
    "FILTER_INVALID",
    "MULTI_YEAR_HISTORICAL_DATA_DISABLED",
    "IDENTITY_CENTER_PREFERENCE_CHANGED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HealthStatusReason) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> HealthStatusReason:
    return cast(HealthStatusReason, data)
