"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ModelTrainingDataChannels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.model_training_data_channel

ModelTrainingDataChannels: TypeAlias = list[
    "capo_cleanroomsml.types.model_training_data_channel.ModelTrainingDataChannel"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ModelTrainingDataChannels) -> list:
    import capo_cleanroomsml.types.model_training_data_channel

    out: list = []
    for item in value:
        out.append(
            capo_cleanroomsml.types.model_training_data_channel._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ModelTrainingDataChannels:
    import capo_cleanroomsml.types.model_training_data_channel

    out: ModelTrainingDataChannels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.model_training_data_channel._deserialize_json(item)
        )
    return out
