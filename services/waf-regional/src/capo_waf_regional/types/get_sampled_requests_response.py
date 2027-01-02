"""Generated from Smithy shape ``com.amazonaws.wafregional#GetSampledRequestsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.population_size
    import capo_waf_regional.types.sampled_http_requests
    import capo_waf_regional.types.time_window


class GetSampledRequestsResponse(TypedDict, closed=True):
    sampled_requests: NotRequired[
        "capo_waf_regional.types.sampled_http_requests.SampledHTTPRequests"
    ]
    """<p>A complex type that contains detailed information about each of the requests in the sample.</p>"""
    population_size: "capo_waf_regional.types.population_size.PopulationSize"
    """<p>The total number of requests from which <code>GetSampledRequests</code> got a sample of <code>MaxItems</code> requests. If <code>PopulationSize</code> is less than <code>MaxItems</code>, the sample includes every request that your AWS resource received during the specified time range.</p>"""
    time_window: NotRequired["capo_waf_regional.types.time_window.TimeWindow"]
    """<p>Usually, <code>TimeWindow</code> is the time range that you specified in the <code>GetSampledRequests</code> request. However, if your AWS resource received more than 5,000 requests during the time range that you specified in the request, <code>GetSampledRequests</code> returns the time range for the first 5,000 requests. Times are in Coordinated Universal Time (UTC) format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSampledRequestsResponse:
    out: GetSampledRequestsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SampledRequests") is not None:
        import capo_waf_regional.types.sampled_http_requests

        out["sampled_requests"] = (
            capo_waf_regional.types.sampled_http_requests._deserialize_aws_json_1_1(
                data["SampledRequests"]
            )
        )
    if data.get("PopulationSize") is not None:
        out["population_size"] = data["PopulationSize"]
    else:
        out["population_size"] = 0
    if data.get("TimeWindow") is not None:
        import capo_waf_regional.types.time_window

        out["time_window"] = (
            capo_waf_regional.types.time_window._deserialize_aws_json_1_1(
                data["TimeWindow"]
            )
        )
    return out
