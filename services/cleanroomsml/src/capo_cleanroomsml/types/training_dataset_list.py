"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#TrainingDatasetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.training_dataset_summary

TrainingDatasetList: TypeAlias = list[
    "capo_cleanroomsml.types.training_dataset_summary.TrainingDatasetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrainingDatasetList:
    import capo_cleanroomsml.types.training_dataset_summary

    out: TrainingDatasetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.training_dataset_summary._deserialize_json(item)
        )
    return out
