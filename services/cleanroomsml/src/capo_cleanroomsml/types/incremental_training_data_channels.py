"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#IncrementalTrainingDataChannels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.incremental_training_data_channel

IncrementalTrainingDataChannels: TypeAlias = list[
    "capo_cleanroomsml.types.incremental_training_data_channel.IncrementalTrainingDataChannel"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IncrementalTrainingDataChannels) -> list:
    import capo_cleanroomsml.types.incremental_training_data_channel

    out: list = []
    for item in value:
        out.append(
            capo_cleanroomsml.types.incremental_training_data_channel._serialize_json(
                item
            )
        )
    return out
