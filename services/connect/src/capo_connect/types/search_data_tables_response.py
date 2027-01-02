"""Generated from Smithy shape ``com.amazonaws.connect#SearchDataTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.data_table_list
    import capo_connect.types.next_token


class SearchDataTablesResponse(TypedDict, closed=True):
    data_tables: NotRequired["capo_connect.types.data_table_list.DataTableList"]
    """<p>An array of data tables matching the search criteria with the same structure as DescribeTable except Version, VersionDescription, and LockVersion are omitted.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The approximate number of data tables that matched the search criteria.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchDataTablesResponse:
    out: SearchDataTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataTables") is not None:
        import capo_connect.types.data_table_list

        out["data_tables"] = capo_connect.types.data_table_list._deserialize_json(
            data["DataTables"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
