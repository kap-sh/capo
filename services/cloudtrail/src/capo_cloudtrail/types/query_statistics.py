"""Generated from Smithy shape ``com.amazonaws.cloudtrail#QueryStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.integer
    import capo_cloudtrail.types.long


class QueryStatistics(TypedDict, closed=True):
    results_count: NotRequired["capo_cloudtrail.types.integer.Integer"]
    """<p>The number of results returned.</p>"""
    total_results_count: NotRequired["capo_cloudtrail.types.integer.Integer"]
    """<p>The total number of results returned by a query.</p>"""
    bytes_scanned: NotRequired["capo_cloudtrail.types.long.Long"]
    """<p>The total bytes that the query scanned in the event data store. This value matches the number of bytes for which your account is billed for the query, unless the query is still running.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QueryStatistics:
    out: QueryStatistics = {}  # type: ignore[typeddict-item]
    if data.get("ResultsCount") is not None:
        out["results_count"] = data["ResultsCount"]
    if data.get("TotalResultsCount") is not None:
        out["total_results_count"] = data["TotalResultsCount"]
    if data.get("BytesScanned") is not None:
        out["bytes_scanned"] = data["BytesScanned"]
    return out
