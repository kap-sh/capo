"""Generated from Smithy shape ``com.amazonaws.apiportal#EventStatus``."""

from typing import Literal, TypeAlias, cast

"""Lifecycle status of a security event."""
EventStatus: TypeAlias = Literal[
    "EVENT_STARTED",
    "EVENT_IN_PROGRESS",
    "EVENT_ENDED",
]


# --- restJson1 ser/de ---
def serialize_json(value: EventStatus) -> str:
    return value


def deserialize_json(data: str) -> EventStatus:
    return cast(EventStatus, data)
