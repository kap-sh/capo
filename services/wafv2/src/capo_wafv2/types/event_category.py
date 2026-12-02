"""Generated from Smithy shape ``com.amazonaws.wafv2#EventCategory``."""

from typing import Literal, TypeAlias, cast

EventCategory: TypeAlias = Literal["API_SECURITY",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventCategory) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> EventCategory:
    return cast(EventCategory, data)
