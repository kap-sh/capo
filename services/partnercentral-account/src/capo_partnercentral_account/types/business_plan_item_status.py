"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanItemStatus``."""

from typing import Literal, TypeAlias, cast

BusinessPlanItemStatus: TypeAlias = Literal[
    "NOT_STARTED",
    "ON_TRACK",
    "AT_RISK",
    "DROPPED",
    "COMPLETED",
    "MISSED",
    "NOT_COMPLETE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanItemStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BusinessPlanItemStatus:
    return cast(BusinessPlanItemStatus, data)
