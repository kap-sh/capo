"""Generated from Smithy shape ``com.amazonaws.opensearch#ListIngestionStreamsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_max_results
    import capo_opensearch.types.next_token


class ListIngestionStreamsRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain to list ingestion streams for.</p>"""
    max_results: NotRequired[
        "capo_opensearch.types.ingestion_max_results.IngestionMaxResults"
    ]
    """<p>The maximum number of results to return. Valid values are 1 to 100. If you don't specify a value, the default is 100. You can use <code>nextToken</code> to get the next page of results.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>If your initial <code>ListIngestionStreams</code> operation returns a <code>nextToken</code>, you can include the returned <code>nextToken</code> in subsequent <code>ListIngestionStreams</code> operations, which returns results in the next page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIngestionStreamsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListIngestionStreamsRequest:
    out: ListIngestionStreamsRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
