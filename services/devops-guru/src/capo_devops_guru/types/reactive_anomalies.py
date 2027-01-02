"""Generated from Smithy shape ``com.amazonaws.devopsguru#ReactiveAnomalies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.reactive_anomaly_summary

ReactiveAnomalies: TypeAlias = list[
    "capo_devops_guru.types.reactive_anomaly_summary.ReactiveAnomalySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReactiveAnomalies:
    import capo_devops_guru.types.reactive_anomaly_summary

    out: ReactiveAnomalies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.reactive_anomaly_summary._deserialize_json(item)
        )
    return out
