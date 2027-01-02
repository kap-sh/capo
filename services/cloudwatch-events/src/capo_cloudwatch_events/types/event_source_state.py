"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#EventSourceState``."""

from typing import Literal, TypeAlias, cast

EventSourceState: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
    "DELETED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> EventSourceState:
    return cast(EventSourceState, data)
