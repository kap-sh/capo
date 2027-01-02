"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#MLInputChannelsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.ml_input_channel_summary

MLInputChannelsList: TypeAlias = list[
    "capo_cleanroomsml.types.ml_input_channel_summary.MLInputChannelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MLInputChannelsList:
    import capo_cleanroomsml.types.ml_input_channel_summary

    out: MLInputChannelsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.ml_input_channel_summary._deserialize_json(item)
        )
    return out
