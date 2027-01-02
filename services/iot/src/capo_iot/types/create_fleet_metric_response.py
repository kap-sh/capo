"""Generated from Smithy shape ``com.amazonaws.iot#CreateFleetMetricResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.fleet_metric_arn
    import capo_iot.types.fleet_metric_name


class CreateFleetMetricResponse(TypedDict, closed=True):
    metric_name: NotRequired["capo_iot.types.fleet_metric_name.FleetMetricName"]
    """<p>The name of the fleet metric to create.</p>"""
    metric_arn: NotRequired["capo_iot.types.fleet_metric_arn.FleetMetricArn"]
    """<p>The Amazon Resource Name (ARN) of the new fleet metric.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFleetMetricResponse:
    out: CreateFleetMetricResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    if data.get("metricArn") is not None:
        out["metric_arn"] = data["metricArn"]
    return out
