"""Generated from Smithy shape ``com.amazonaws.devopsguru#LogAnomalyShowcases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.log_anomaly_showcase

LogAnomalyShowcases: TypeAlias = list[
    "capo_devops_guru.types.log_anomaly_showcase.LogAnomalyShowcase"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LogAnomalyShowcases:
    import capo_devops_guru.types.log_anomaly_showcase

    out: LogAnomalyShowcases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.log_anomaly_showcase._deserialize_json(item))
    return out
