"""Generated from Smithy shape ``com.amazonaws.finspacedata#DataViewList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.data_view_summary

DataViewList: TypeAlias = list[
    "capo_finspace_data.types.data_view_summary.DataViewSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataViewList:
    import capo_finspace_data.types.data_view_summary

    out: DataViewList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace_data.types.data_view_summary._deserialize_json(item))
    return out
