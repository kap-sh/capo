"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeMetricAttributionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class DescribeMetricAttributionRequest(TypedDict, closed=True):
    metric_attribution_arn: "capo_personalize.types.arn.Arn"
    """<p>The metric attribution's Amazon Resource Name (ARN).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeMetricAttributionRequest) -> dict:
    out: dict = {}
    out["metricAttributionArn"] = value["metric_attribution_arn"]
    return out
