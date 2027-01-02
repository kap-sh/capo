"""Generated from Smithy shape ``com.amazonaws.entityresolution#RecordMatchingModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.record_matching_model

RecordMatchingModelList: TypeAlias = list[
    "capo_entityresolution.types.record_matching_model.RecordMatchingModel"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordMatchingModelList) -> list:
    import capo_entityresolution.types.record_matching_model

    out: list = []
    for item in value:
        out.append(
            capo_entityresolution.types.record_matching_model._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> RecordMatchingModelList:
    import capo_entityresolution.types.record_matching_model

    out: RecordMatchingModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.record_matching_model._deserialize_json(item)
        )
    return out
