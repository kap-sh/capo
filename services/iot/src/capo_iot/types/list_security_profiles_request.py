"""Generated from Smithy shape ``com.amazonaws.iot#ListSecurityProfilesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.dimension_name
    import capo_iot.types.max_results
    import capo_iot.types.metric_name
    import capo_iot.types.next_token


class ListSecurityProfilesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""
    max_results: NotRequired["capo_iot.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at one time.</p>"""
    dimension_name: NotRequired["capo_iot.types.dimension_name.DimensionName"]
    """<p>A filter to limit results to the security profiles that use the defined dimension. Cannot be used with <code>metricName</code> </p>"""
    metric_name: NotRequired["capo_iot.types.metric_name.MetricName"]
    """<p> The name of the custom metric. Cannot be used with <code>dimensionName</code>. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSecurityProfilesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSecurityProfilesRequest:
    out: ListSecurityProfilesRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("dimensionName") is not None:
        out["dimension_name"] = data["dimensionName"]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    return out
