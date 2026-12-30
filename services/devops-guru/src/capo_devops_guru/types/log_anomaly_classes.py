"""Generated from Smithy shape ``com.amazonaws.devopsguru#LogAnomalyClasses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.log_anomaly_class

LogAnomalyClasses: TypeAlias = list[
    "capo_devops_guru.types.log_anomaly_class.LogAnomalyClass"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> LogAnomalyClasses:
    import capo_devops_guru.types.log_anomaly_class

    out: LogAnomalyClasses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.log_anomaly_class.deserialize_json(item))
    return out
