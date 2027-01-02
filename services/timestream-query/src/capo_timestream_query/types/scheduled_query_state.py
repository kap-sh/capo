"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ScheduledQueryState``."""

from typing import Literal, TypeAlias, cast

ScheduledQueryState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ScheduledQueryState) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ScheduledQueryState:
    return cast(ScheduledQueryState, data)
