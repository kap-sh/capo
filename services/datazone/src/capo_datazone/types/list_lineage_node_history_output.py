"""Generated from Smithy shape ``com.amazonaws.datazone#ListLineageNodeHistoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.lineage_node_summaries
    import capo_datazone.types.pagination_token


class ListLineageNodeHistoryOutput(TypedDict, closed=True):
    nodes: NotRequired[
        "capo_datazone.types.lineage_node_summaries.LineageNodeSummaries"
    ]
    """<p>The nodes returned by the ListLineageNodeHistory action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of history items is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of items, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageNodeHistory to list the next set of items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLineageNodeHistoryOutput:
    out: ListLineageNodeHistoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("nodes") is not None:
        import capo_datazone.types.lineage_node_summaries

        out["nodes"] = capo_datazone.types.lineage_node_summaries._deserialize_json(
            data["nodes"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
