"""Generated from Smithy shape ``com.amazonaws.ec2#GetCapacityManagerMetricDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.metric_data_result_set
    import capo_ec2.types.next_token


class GetCapacityManagerMetricDataResult(TypedDict, closed=True):
    metric_data_results: NotRequired[
        "capo_ec2.types.metric_data_result_set.MetricDataResultSet"
    ]
    """<p> The metric data points returned by the query. Each result contains dimension values, timestamp, and metric values with their associated statistics. </p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p> The token to use to retrieve the next page of results. This value is null when there are no more results to return. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetCapacityManagerMetricDataResult:
    out: GetCapacityManagerMetricDataResult = {}  # type: ignore[typeddict-item]
    child_metric_data_results = el.find("metricDataResultSet")
    if child_metric_data_results is not None:
        import capo_ec2.types.metric_data_result_set

        out["metric_data_results"] = (
            capo_ec2.types.metric_data_result_set._deserialize_ec2_query(
                child_metric_data_results
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
