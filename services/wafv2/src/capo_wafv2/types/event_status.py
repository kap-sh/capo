"""Generated from Smithy shape ``com.amazonaws.wafv2#EventStatus``."""

from typing import Literal, TypeAlias, cast

EventStatus: TypeAlias = Literal[
    "EVENT_STARTED",
    "EVENT_IN_PROGRESS",
    "EVENT_COMPLETED",
    "EVENT_ENDED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> EventStatus:
    return cast(EventStatus, data)
