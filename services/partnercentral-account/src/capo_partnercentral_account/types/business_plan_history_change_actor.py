"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryChangeActor``."""

from typing import Literal, TypeAlias, cast

BusinessPlanHistoryChangeActor: TypeAlias = Literal[
    "PARTNER",
    "AWS",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BusinessPlanHistoryChangeActor:
    return cast(BusinessPlanHistoryChangeActor, data)
