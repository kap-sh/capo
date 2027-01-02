"""Generated from Smithy shape ``com.amazonaws.wafv2#EventCategory``."""

from typing import Literal, TypeAlias, cast

EventCategory: TypeAlias = Literal["API_SECURITY",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> EventCategory:
    return cast(EventCategory, data)
