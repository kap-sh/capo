"""Generated from Smithy shape ``com.amazonaws.quicksight#RowInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.long


class RowInfo(TypedDict, closed=True):
    rows_ingested: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The number of rows that were ingested.</p>"""
    rows_dropped: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The number of rows that were not ingested.</p>"""
    total_rows_in_dataset: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The total number of rows in the dataset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RowInfo:
    out: RowInfo = {}  # type: ignore[typeddict-item]
    if data.get("RowsIngested") is not None:
        out["rows_ingested"] = data["RowsIngested"]
    if data.get("RowsDropped") is not None:
        out["rows_dropped"] = data["RowsDropped"]
    if data.get("TotalRowsInDataset") is not None:
        out["total_rows_in_dataset"] = data["TotalRowsInDataset"]
    return out
