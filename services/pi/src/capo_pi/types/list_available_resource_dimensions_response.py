"""Generated from Smithy shape ``com.amazonaws.pi#ListAvailableResourceDimensionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pi.types.metric_dimensions_list
    import capo_pi.types.next_token


class ListAvailableResourceDimensionsResponse(TypedDict, closed=True):
    metric_dimensions: NotRequired[
        "capo_pi.types.metric_dimensions_list.MetricDimensionsList"
    ]
    """<p>The dimension information returned for requested metric types.</p>"""
    next_token: NotRequired["capo_pi.types.next_token.NextToken"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAvailableResourceDimensionsResponse:
    out: ListAvailableResourceDimensionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetricDimensions") is not None:
        import capo_pi.types.metric_dimensions_list

        out["metric_dimensions"] = (
            capo_pi.types.metric_dimensions_list._deserialize_aws_json_1_1(
                data["MetricDimensions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAvailableResourceDimensionsResponse:
    out: ListAvailableResourceDimensionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetricDimensions") is not None:
        import capo_pi.types.metric_dimensions_list

        out["metric_dimensions"] = (
            capo_pi.types.metric_dimensions_list._deserialize_cbor(
                data["MetricDimensions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
