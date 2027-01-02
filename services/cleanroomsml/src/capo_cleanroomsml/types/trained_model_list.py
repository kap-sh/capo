"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#TrainedModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.trained_model_summary

TrainedModelList: TypeAlias = list[
    "capo_cleanroomsml.types.trained_model_summary.TrainedModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrainedModelList:
    import capo_cleanroomsml.types.trained_model_summary

    out: TrainedModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.trained_model_summary._deserialize_json(item)
        )
    return out
