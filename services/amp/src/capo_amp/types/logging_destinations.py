"""Generated from Smithy shape ``com.amazonaws.amp#LoggingDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amp.types.logging_destination

LoggingDestinations: TypeAlias = list[
    "capo_amp.types.logging_destination.LoggingDestination"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LoggingDestinations) -> list:
    import capo_amp.types.logging_destination

    out: list = []
    for item in value:
        out.append(capo_amp.types.logging_destination._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LoggingDestinations:
    import capo_amp.types.logging_destination

    out: LoggingDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amp.types.logging_destination._deserialize_json(item))
    return out
