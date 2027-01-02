"""Generated from Smithy shape ``com.amazonaws.iot#MetricNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.metric_name

MetricNames: TypeAlias = list["capo_iot.types.metric_name.MetricName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricNames:
    return [item for item in data if item is not None]
