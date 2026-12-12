"""Generated from Smithy shape ``com.amazonaws.opensearch#ListIngestionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_job_summaries
    import capo_opensearch.types.next_token


class ListIngestionJobsResponse(TypedDict, closed=True):
    ingestion_job_summaries: NotRequired[
        "capo_opensearch.types.ingestion_job_summaries.IngestionJobSummaries"
    ]
    """<p>Summary information about each ingestion job.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIngestionJobsResponse) -> dict:
    out: dict = {}
    if "ingestion_job_summaries" in value:
        import capo_opensearch.types.ingestion_job_summaries

        out["IngestionJobSummaries"] = (
            capo_opensearch.types.ingestion_job_summaries.serialize_json(
                value["ingestion_job_summaries"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListIngestionJobsResponse:
    out: ListIngestionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionJobSummaries") is not None:
        import capo_opensearch.types.ingestion_job_summaries

        out["ingestion_job_summaries"] = (
            capo_opensearch.types.ingestion_job_summaries.deserialize_json(
                data["IngestionJobSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
