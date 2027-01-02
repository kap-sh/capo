"""Generated from Smithy shape ``com.amazonaws.forecast#Monitors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.monitor_summary

Monitors: TypeAlias = list["capo_forecast.types.monitor_summary.MonitorSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Monitors:
    import capo_forecast.types.monitor_summary

    out: Monitors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.monitor_summary._deserialize_aws_json_1_1(item))
    return out
