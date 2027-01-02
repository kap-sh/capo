"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#EventPublishers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.event_publisher

EventPublishers: TypeAlias = list[
    "capo_codeguruprofiler.types.event_publisher.EventPublisher"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventPublishers) -> list:
    return list(value)


def _deserialize_json(data: list) -> EventPublishers:
    return [item for item in data if item is not None]
