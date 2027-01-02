"""Generated from Smithy shape ``com.amazonaws.ec2#GetCapacityManagerMetricDimensionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.metric_dimension_result_set
    import capo_ec2.types.next_token


class GetCapacityManagerMetricDimensionsResult(TypedDict, closed=True):
    metric_dimension_results: NotRequired[
        "capo_ec2.types.metric_dimension_result_set.MetricDimensionResultSet"
    ]
    """<p> The available dimension combinations that have data within the specified time range and filters. </p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p> The token to use to retrieve the next page of results. This value is null when there are no more results to return. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetCapacityManagerMetricDimensionsResult:
    out: GetCapacityManagerMetricDimensionsResult = {}  # type: ignore[typeddict-item]
    child_metric_dimension_results = el.find("metricDimensionResultSet")
    if child_metric_dimension_results is not None:
        import capo_ec2.types.metric_dimension_result_set

        out["metric_dimension_results"] = (
            capo_ec2.types.metric_dimension_result_set._deserialize_ec2_query(
                child_metric_dimension_results
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
