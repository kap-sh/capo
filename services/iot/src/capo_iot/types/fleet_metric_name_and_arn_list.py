"""Generated from Smithy shape ``com.amazonaws.iot#FleetMetricNameAndArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.fleet_metric_name_and_arn

FleetMetricNameAndArnList: TypeAlias = list[
    "capo_iot.types.fleet_metric_name_and_arn.FleetMetricNameAndArn"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FleetMetricNameAndArnList:
    import capo_iot.types.fleet_metric_name_and_arn

    out: FleetMetricNameAndArnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.fleet_metric_name_and_arn._deserialize_json(item))
    return out
