"""Generated from Smithy shape ``com.amazonaws.notifications#EventRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.event_rule_structure

EventRules: TypeAlias = list[
    "capo_notifications.types.event_rule_structure.EventRuleStructure"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> EventRules:
    import capo_notifications.types.event_rule_structure

    out: EventRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_notifications.types.event_rule_structure.deserialize_json(item))
    return out
