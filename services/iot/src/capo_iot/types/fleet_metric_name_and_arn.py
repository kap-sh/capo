"""Generated from Smithy shape ``com.amazonaws.iot#FleetMetricNameAndArn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.fleet_metric_arn
    import capo_iot.types.fleet_metric_name


class FleetMetricNameAndArn(TypedDict, closed=True):
    metric_name: NotRequired["capo_iot.types.fleet_metric_name.FleetMetricName"]
    """<p>The fleet metric name.</p>"""
    metric_arn: NotRequired["capo_iot.types.fleet_metric_arn.FleetMetricArn"]
    """<p>The fleet metric ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FleetMetricNameAndArn:
    out: FleetMetricNameAndArn = {}  # type: ignore[typeddict-item]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    if data.get("metricArn") is not None:
        out["metric_arn"] = data["metricArn"]
    return out
