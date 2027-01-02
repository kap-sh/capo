"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#CollaborationTrainedModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.collaboration_trained_model_summary

CollaborationTrainedModelList: TypeAlias = list[
    "capo_cleanroomsml.types.collaboration_trained_model_summary.CollaborationTrainedModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationTrainedModelList:
    import capo_cleanroomsml.types.collaboration_trained_model_summary

    out: CollaborationTrainedModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.collaboration_trained_model_summary._deserialize_json(
                item
            )
        )
    return out
