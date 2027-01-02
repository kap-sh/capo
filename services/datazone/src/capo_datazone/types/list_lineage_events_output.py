"""Generated from Smithy shape ``com.amazonaws.datazone#ListLineageEventsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.lineage_event_summaries
    import capo_datazone.types.pagination_token


class ListLineageEventsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.lineage_event_summaries.LineageEventSummaries"
    ]
    """<p>The results of the ListLineageEvents action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of lineage events is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of lineage events, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageEvents to list the next set of lineage events.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLineageEventsOutput:
    out: ListLineageEventsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.lineage_event_summaries

        out["items"] = capo_datazone.types.lineage_event_summaries._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
