"""Generated from Smithy shape ``com.amazonaws.m2#DataSetImportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.data_set_import_item

DataSetImportList: TypeAlias = list[
    "capo_m2.types.data_set_import_item.DataSetImportItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetImportList) -> list:
    import capo_m2.types.data_set_import_item

    out: list = []
    for item in value:
        out.append(capo_m2.types.data_set_import_item._serialize_json(item))
    return out
