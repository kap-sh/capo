"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfBatchSuccessfulResultModel``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.batch_successful_result_model

__listOfBatchSuccessfulResultModel: TypeAlias = list[
    "capo_medialive.types.batch_successful_result_model.BatchSuccessfulResultModel"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfBatchSuccessfulResultModel:
    import capo_medialive.types.batch_successful_result_model

    out: __listOfBatchSuccessfulResultModel = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.batch_successful_result_model._deserialize_json(item)
        )
    return out
