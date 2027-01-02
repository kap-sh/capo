"""Generated from Smithy shape ``com.amazonaws.personalize#ListMetricAttributionMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.metric_attributes
    import capo_personalize.types.next_token


class ListMetricAttributionMetricsResponse(TypedDict, closed=True):
    metrics: NotRequired["capo_personalize.types.metric_attributes.MetricAttributes"]
    """<p>The metrics for the specified metric attribution.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous <code>ListMetricAttributionMetricsResponse</code> request to retrieve the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMetricAttributionMetricsResponse:
    out: ListMetricAttributionMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("metrics") is not None:
        import capo_personalize.types.metric_attributes

        out["metrics"] = (
            capo_personalize.types.metric_attributes._deserialize_aws_json_1_1(
                data["metrics"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
