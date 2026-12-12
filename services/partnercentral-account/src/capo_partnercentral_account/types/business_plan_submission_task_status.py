"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanSubmissionTaskStatus``."""

from typing import Literal, TypeAlias, cast

BusinessPlanSubmissionTaskStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
    "CANCELED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanSubmissionTaskStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> BusinessPlanSubmissionTaskStatus:
    return cast(BusinessPlanSubmissionTaskStatus, data)
