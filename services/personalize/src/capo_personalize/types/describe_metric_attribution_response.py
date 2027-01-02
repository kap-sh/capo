"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeMetricAttributionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.metric_attribution


class DescribeMetricAttributionResponse(TypedDict, closed=True):
    metric_attribution: NotRequired[
        "capo_personalize.types.metric_attribution.MetricAttribution"
    ]
    """<p>The details of the metric attribution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMetricAttributionResponse:
    out: DescribeMetricAttributionResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricAttribution") is not None:
        import capo_personalize.types.metric_attribution

        out["metric_attribution"] = (
            capo_personalize.types.metric_attribution._deserialize_aws_json_1_1(
                data["metricAttribution"]
            )
        )
    return out
