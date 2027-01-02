"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#CollaborationTrainedModelExportJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.collaboration_trained_model_export_job_summary

CollaborationTrainedModelExportJobList: TypeAlias = list[
    "capo_cleanroomsml.types.collaboration_trained_model_export_job_summary.CollaborationTrainedModelExportJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationTrainedModelExportJobList:
    import capo_cleanroomsml.types.collaboration_trained_model_export_job_summary

    out: CollaborationTrainedModelExportJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.collaboration_trained_model_export_job_summary._deserialize_json(
                item
            )
        )
    return out
