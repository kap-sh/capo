"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryAction``."""

from typing import Literal, TypeAlias, cast

BusinessPlanHistoryAction: TypeAlias = Literal[
    "CREATE",
    "UPDATE",
    "DELETE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanHistoryAction) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> BusinessPlanHistoryAction:
    return cast(BusinessPlanHistoryAction, data)
