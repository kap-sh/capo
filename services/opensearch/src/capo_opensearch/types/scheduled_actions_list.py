"""Generated from Smithy shape ``com.amazonaws.opensearch#ScheduledActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.scheduled_action

ScheduledActionsList: TypeAlias = list[
    "capo_opensearch.types.scheduled_action.ScheduledAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScheduledActionsList:
    import capo_opensearch.types.scheduled_action

    out: ScheduledActionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.scheduled_action._deserialize_json(item))
    return out
