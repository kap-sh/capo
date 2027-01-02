"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfBatchFailedResultModel``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.batch_failed_result_model

__listOfBatchFailedResultModel: TypeAlias = list[
    "capo_medialive.types.batch_failed_result_model.BatchFailedResultModel"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfBatchFailedResultModel:
    import capo_medialive.types.batch_failed_result_model

    out: __listOfBatchFailedResultModel = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.batch_failed_result_model._deserialize_json(item)
        )
    return out
