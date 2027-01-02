"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanItemType``."""

from typing import Literal, TypeAlias, cast

BusinessPlanItemType: TypeAlias = Literal[
    "GOAL",
    "KPI",
    "INITIATIVE",
    "ACTIVITY",
    "PARTNERSHIP_GOAL",
    "STRATEGIC_GOAL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanItemType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BusinessPlanItemType:
    return cast(BusinessPlanItemType, data)
