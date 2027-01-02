"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#CollaborationTrainedModelInferenceJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.collaboration_trained_model_inference_job_summary

CollaborationTrainedModelInferenceJobList: TypeAlias = list[
    "capo_cleanroomsml.types.collaboration_trained_model_inference_job_summary.CollaborationTrainedModelInferenceJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationTrainedModelInferenceJobList:
    import capo_cleanroomsml.types.collaboration_trained_model_inference_job_summary

    out: CollaborationTrainedModelInferenceJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.collaboration_trained_model_inference_job_summary._deserialize_json(
                item
            )
        )
    return out
