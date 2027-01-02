"""Generated from Smithy shape ``com.amazonaws.personalizeevents#ActionInteractionsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_events.types.action_interaction

ActionInteractionsList: TypeAlias = list[
    "capo_personalize_events.types.action_interaction.ActionInteraction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ActionInteractionsList) -> list:
    import capo_personalize_events.types.action_interaction

    out: list = []
    for item in value:
        out.append(
            capo_personalize_events.types.action_interaction._serialize_json(item)
        )
    return out


def _redact_sensitive(value: ActionInteractionsList) -> list[Any]:
    import capo_personalize_events.types.action_interaction

    return [
        capo_personalize_events.types.action_interaction._redact_sensitive(item)
        for item in value
    ]
