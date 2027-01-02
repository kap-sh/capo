"""Generated from Smithy shape ``com.amazonaws.swf#DecisionTaskTimeoutType``."""

from typing import Literal, TypeAlias, cast

DecisionTaskTimeoutType: TypeAlias = Literal[
    "START_TO_CLOSE",
    "SCHEDULE_TO_START",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> DecisionTaskTimeoutType:
    return cast(DecisionTaskTimeoutType, data)
