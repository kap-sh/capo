"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryScope``."""

from typing import Literal, TypeAlias, cast

BusinessPlanHistoryScope: TypeAlias = Literal[
    "PLAN",
    "ITEM",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanHistoryScope) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BusinessPlanHistoryScope:
    return cast(BusinessPlanHistoryScope, data)
