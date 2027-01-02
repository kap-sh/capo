"""Generated from Smithy shape ``com.amazonaws.costexplorer#AnomalyMonitors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.anomaly_monitor

AnomalyMonitors: TypeAlias = list[
    "capo_cost_explorer.types.anomaly_monitor.AnomalyMonitor"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnomalyMonitors:
    import capo_cost_explorer.types.anomaly_monitor

    out: AnomalyMonitors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.anomaly_monitor._deserialize_aws_json_1_1(item)
        )
    return out
