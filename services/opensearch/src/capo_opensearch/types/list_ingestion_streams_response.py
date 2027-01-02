"""Generated from Smithy shape ``com.amazonaws.opensearch#ListIngestionStreamsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_summaries
    import capo_opensearch.types.next_token


class ListIngestionStreamsResponse(TypedDict, closed=True):
    ingestion_stream_summaries: NotRequired[
        "capo_opensearch.types.ingestion_stream_summaries.IngestionStreamSummaries"
    ]
    """<p>Summary information about each ingestion stream.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIngestionStreamsResponse:
    out: ListIngestionStreamsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionStreamSummaries") is not None:
        import capo_opensearch.types.ingestion_stream_summaries

        out["ingestion_stream_summaries"] = (
            capo_opensearch.types.ingestion_stream_summaries._deserialize_json(
                data["IngestionStreamSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
