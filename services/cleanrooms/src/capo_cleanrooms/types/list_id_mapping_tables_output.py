"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ListIdMappingTablesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.id_mapping_table_summary_list
    import capo_cleanrooms.types.pagination_token


class ListIdMappingTablesOutput(TypedDict, closed=True):
    id_mapping_table_summaries: (
        "capo_cleanrooms.types.id_mapping_table_summary_list.IdMappingTableSummaryList"
    )
    """<p>The summary information of the ID mapping tables that you requested.</p>"""
    next_token: NotRequired["capo_cleanrooms.types.pagination_token.PaginationToken"]
    """<p>The token value provided to access the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIdMappingTablesOutput:
    out: ListIdMappingTablesOutput = {}  # type: ignore[typeddict-item]
    if data.get("idMappingTableSummaries") is not None:
        import capo_cleanrooms.types.id_mapping_table_summary_list

        out["id_mapping_table_summaries"] = (
            capo_cleanrooms.types.id_mapping_table_summary_list._deserialize_json(
                data["idMappingTableSummaries"]
            )
        )
    else:
        out["id_mapping_table_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
