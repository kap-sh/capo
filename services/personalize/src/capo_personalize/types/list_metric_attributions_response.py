"""Generated from Smithy shape ``com.amazonaws.personalize#ListMetricAttributionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.metric_attributions
    import capo_personalize.types.next_token


class ListMetricAttributionsResponse(TypedDict, closed=True):
    metric_attributions: NotRequired[
        "capo_personalize.types.metric_attributions.MetricAttributions"
    ]
    """<p>The list of metric attributions.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMetricAttributionsResponse:
    out: ListMetricAttributionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricAttributions") is not None:
        import capo_personalize.types.metric_attributions

        out["metric_attributions"] = (
            capo_personalize.types.metric_attributions._deserialize_aws_json_1_1(
                data["metricAttributions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
