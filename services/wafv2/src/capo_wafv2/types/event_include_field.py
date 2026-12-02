"""Generated from Smithy shape ``com.amazonaws.wafv2#EventIncludeField``."""

from typing import Literal, TypeAlias, cast

EventIncludeField: TypeAlias = Literal["TIMELINE",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventIncludeField) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> EventIncludeField:
    return cast(EventIncludeField, data)
