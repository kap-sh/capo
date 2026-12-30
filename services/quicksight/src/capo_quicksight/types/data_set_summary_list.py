"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_summary

DataSetSummaryList: TypeAlias = list[
    "capo_quicksight.types.data_set_summary.DataSetSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DataSetSummaryList:
    import capo_quicksight.types.data_set_summary

    out: DataSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.data_set_summary.deserialize_json(item))
    return out
