"""Generated from Smithy shape ``com.amazonaws.iot#DescribeFleetMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.fleet_metric_name


class DescribeFleetMetricRequest(TypedDict, closed=True):
    metric_name: "capo_iot.types.fleet_metric_name.FleetMetricName"
    """<p>The name of the fleet metric to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeFleetMetricRequest) -> dict:
    out: dict = {}
    return out
