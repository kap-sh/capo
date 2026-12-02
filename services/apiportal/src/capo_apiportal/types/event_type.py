"""Generated from Smithy shape ``com.amazonaws.apiportal#EventType``."""

from typing import Literal, TypeAlias, cast

"""The kind of security event surfaced for a managed API. Only WAF_API_SECURITY events are returned today; kept as a discriminator so additional per-API event categories can be added later without reshaping the summary."""
EventType: TypeAlias = Literal["WAF_API_SECURITY",]


# --- restJson1 ser/de ---
def serialize_json(value: EventType) -> str:
    return value


def deserialize_json(data: str) -> EventType:
    return cast(EventType, data)
