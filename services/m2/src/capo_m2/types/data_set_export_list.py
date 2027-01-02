"""Generated from Smithy shape ``com.amazonaws.m2#DataSetExportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.data_set_export_item

DataSetExportList: TypeAlias = list[
    "capo_m2.types.data_set_export_item.DataSetExportItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetExportList) -> list:
    import capo_m2.types.data_set_export_item

    out: list = []
    for item in value:
        out.append(capo_m2.types.data_set_export_item._serialize_json(item))
    return out
