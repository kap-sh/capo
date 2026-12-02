"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorSortBy``."""

from typing import Literal, TypeAlias, cast

EventActorSortBy: TypeAlias = Literal["EVENT_COUNT",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventActorSortBy) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> EventActorSortBy:
    return cast(EventActorSortBy, data)
