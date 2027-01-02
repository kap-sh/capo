"""Generated from Smithy shape ``com.amazonaws.codecatalyst#EventLogEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.event_log_entry

EventLogEntries: TypeAlias = list[
    "capo_codecatalyst.types.event_log_entry.EventLogEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventLogEntries:
    import capo_codecatalyst.types.event_log_entry

    out: EventLogEntries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.event_log_entry._deserialize_json(item))
    return out
