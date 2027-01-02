"""Generated from Smithy shape ``com.amazonaws.applicationsignals#LatestChangeEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.change_event

LatestChangeEvents: TypeAlias = list[
    "capo_application_signals.types.change_event.ChangeEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LatestChangeEvents:
    import capo_application_signals.types.change_event

    out: LatestChangeEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.change_event._deserialize_json(item))
    return out
