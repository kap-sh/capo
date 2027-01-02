"""Generated from Smithy shape ``com.amazonaws.quicksight#DatasetParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dataset_parameter

DatasetParameterList: TypeAlias = list[
    "capo_quicksight.types.dataset_parameter.DatasetParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatasetParameterList) -> list:
    import capo_quicksight.types.dataset_parameter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.dataset_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DatasetParameterList:
    import capo_quicksight.types.dataset_parameter

    out: DatasetParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.dataset_parameter._deserialize_json(item))
    return out
