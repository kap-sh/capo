"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ListConfiguredTablesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_summary_list
    import capo_cleanrooms.types.pagination_token


class ListConfiguredTablesOutput(TypedDict, closed=True):
    configured_table_summaries: (
        "capo_cleanrooms.types.configured_table_summary_list.ConfiguredTableSummaryList"
    )
    """<p>The configured tables listed by the request.</p>"""
    next_token: NotRequired["capo_cleanrooms.types.pagination_token.PaginationToken"]
    """<p>The pagination token that's used to fetch the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfiguredTablesOutput:
    out: ListConfiguredTablesOutput = {}  # type: ignore[typeddict-item]
    if data.get("configuredTableSummaries") is not None:
        import capo_cleanrooms.types.configured_table_summary_list

        out["configured_table_summaries"] = (
            capo_cleanrooms.types.configured_table_summary_list._deserialize_json(
                data["configuredTableSummaries"]
            )
        )
    else:
        out["configured_table_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
