"""Generated from Smithy shape ``com.amazonaws.m2#DataSetsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.data_set_summary

DataSetsSummaryList: TypeAlias = list["capo_m2.types.data_set_summary.DataSetSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSetsSummaryList:
    import capo_m2.types.data_set_summary

    out: DataSetsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.data_set_summary._deserialize_json(item))
    return out
