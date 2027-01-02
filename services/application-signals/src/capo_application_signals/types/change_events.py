"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ChangeEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.change_event

ChangeEvents: TypeAlias = list[
    "capo_application_signals.types.change_event.ChangeEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeEvents:
    import capo_application_signals.types.change_event

    out: ChangeEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.change_event._deserialize_json(item))
    return out
