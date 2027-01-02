"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListDataCellsFilterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.data_cells_filter_list
    import capo_lakeformation.types.token


class ListDataCellsFilterResponse(TypedDict, closed=True):
    data_cells_filters: NotRequired[
        "capo_lakeformation.types.data_cells_filter_list.DataCellsFilterList"
    ]
    """<p>A list of <code>DataCellFilter</code> structures.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, if not all requested data cell filters have been returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataCellsFilterResponse:
    out: ListDataCellsFilterResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataCellsFilters") is not None:
        import capo_lakeformation.types.data_cells_filter_list

        out["data_cells_filters"] = (
            capo_lakeformation.types.data_cells_filter_list._deserialize_json(
                data["DataCellsFilters"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
