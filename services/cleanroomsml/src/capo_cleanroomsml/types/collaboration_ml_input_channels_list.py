"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#CollaborationMLInputChannelsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.collaboration_ml_input_channel_summary

CollaborationMLInputChannelsList: TypeAlias = list[
    "capo_cleanroomsml.types.collaboration_ml_input_channel_summary.CollaborationMLInputChannelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationMLInputChannelsList:
    import capo_cleanroomsml.types.collaboration_ml_input_channel_summary

    out: CollaborationMLInputChannelsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.collaboration_ml_input_channel_summary._deserialize_json(
                item
            )
        )
    return out
