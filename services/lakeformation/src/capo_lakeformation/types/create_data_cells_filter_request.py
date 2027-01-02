"""Generated from Smithy shape ``com.amazonaws.lakeformation#CreateDataCellsFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.data_cells_filter


class CreateDataCellsFilterRequest(TypedDict, closed=True):
    table_data: "capo_lakeformation.types.data_cells_filter.DataCellsFilter"
    """<p>A <code>DataCellsFilter</code> structure containing information about the data cells filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataCellsFilterRequest) -> dict:
    out: dict = {}
    import capo_lakeformation.types.data_cells_filter

    out["TableData"] = capo_lakeformation.types.data_cells_filter._serialize_json(
        value["table_data"]
    )
    return out
