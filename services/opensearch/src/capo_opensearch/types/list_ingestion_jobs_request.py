"""Generated from Smithy shape ``com.amazonaws.opensearch#ListIngestionJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_max_results
    import capo_opensearch.types.next_token


class ListIngestionJobsRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain to list ingestion jobs for.</p>"""
    max_results: NotRequired[
        "capo_opensearch.types.ingestion_max_results.IngestionMaxResults"
    ]
    """<p>The maximum number of results to return. Valid values are 1 to 100. If you don't specify a value, the default is 100. You can use <code>nextToken</code> to get the next page of results.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>If your initial <code>ListIngestionJobs</code> operation returns a <code>nextToken</code>, you can include the returned <code>nextToken</code> in subsequent <code>ListIngestionJobs</code> operations, which returns results in the next page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIngestionJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListIngestionJobsRequest:
    out: ListIngestionJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
