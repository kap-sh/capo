"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanItemStage``."""

from typing import Literal, TypeAlias, cast

BusinessPlanItemStage: TypeAlias = Literal[
    "BUILD",
    "MARKET",
    "SELL",
    "ONBOARD",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanItemStage) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BusinessPlanItemStage:
    return cast(BusinessPlanItemStage, data)
