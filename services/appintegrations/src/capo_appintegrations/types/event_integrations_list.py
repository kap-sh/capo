"""Generated from Smithy shape ``com.amazonaws.appintegrations#EventIntegrationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.event_integration

EventIntegrationsList: TypeAlias = list[
    "capo_appintegrations.types.event_integration.EventIntegration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventIntegrationsList:
    import capo_appintegrations.types.event_integration

    out: EventIntegrationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appintegrations.types.event_integration._deserialize_json(item))
    return out
