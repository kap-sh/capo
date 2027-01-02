"""Generated from Smithy shape ``com.amazonaws.securityhub#GetResourcesTrendsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token
    import capo_securityhub.types.resources_trends_filters
    import capo_securityhub.types.timestamp


class GetResourcesTrendsV2Request(TypedDict, closed=True):
    filters: NotRequired[
        "capo_securityhub.types.resources_trends_filters.ResourcesTrendsFilters"
    ]
    """<p>The filters to apply to the resources trend data.</p>"""
    start_time: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The starting timestamp for the time period to analyze resources trends, in ISO 8601 format.</p>"""
    end_time: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The ending timestamp for the time period to analyze resources trends, in ISO 8601 format.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The token to use for paginating results. This value is returned in the response if more results are available.</p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p>The maximum number of trend data points to return in a single response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourcesTrendsV2Request) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_securityhub.types.resources_trends_filters

        out["Filters"] = (
            capo_securityhub.types.resources_trends_filters._serialize_json(
                value["filters"]
            )
        )
    if "start_time" in value:
        import capo_securityhub.types.timestamp

        out["StartTime"] = capo_securityhub.types.timestamp._serialize_json(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_securityhub.types.timestamp

        out["EndTime"] = capo_securityhub.types.timestamp._serialize_json(
            value["end_time"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
