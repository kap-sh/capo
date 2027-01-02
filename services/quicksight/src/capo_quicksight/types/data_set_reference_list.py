"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_reference

DataSetReferenceList: TypeAlias = list[
    "capo_quicksight.types.data_set_reference.DataSetReference"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetReferenceList) -> list:
    import capo_quicksight.types.data_set_reference

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.data_set_reference._serialize_json(item))
    return out
