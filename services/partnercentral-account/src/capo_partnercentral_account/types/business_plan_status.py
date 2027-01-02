"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanStatus``."""

from typing import Literal, TypeAlias, cast

BusinessPlanStatus: TypeAlias = Literal[
    "DRAFT",
    "ACTIVE",
    "CANCELED",
    "COMPLETED",
    "IN_REVIEW",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BusinessPlanStatus:
    return cast(BusinessPlanStatus, data)
