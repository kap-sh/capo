"""Generated from Smithy shape ``com.amazonaws.costexplorer#Anomalies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.anomaly

Anomalies: TypeAlias = list["capo_cost_explorer.types.anomaly.Anomaly"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Anomalies:
    import capo_cost_explorer.types.anomaly

    out: Anomalies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cost_explorer.types.anomaly._deserialize_aws_json_1_1(item))
    return out
