"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#TrainedModelInferenceJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.trained_model_inference_job_summary

TrainedModelInferenceJobList: TypeAlias = list[
    "capo_cleanroomsml.types.trained_model_inference_job_summary.TrainedModelInferenceJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrainedModelInferenceJobList:
    import capo_cleanroomsml.types.trained_model_inference_job_summary

    out: TrainedModelInferenceJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.trained_model_inference_job_summary._deserialize_json(
                item
            )
        )
    return out
