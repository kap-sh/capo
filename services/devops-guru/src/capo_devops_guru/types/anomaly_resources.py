"""Generated from Smithy shape ``com.amazonaws.devopsguru#AnomalyResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.anomaly_resource

AnomalyResources: TypeAlias = list[
    "capo_devops_guru.types.anomaly_resource.AnomalyResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnomalyResources:
    import capo_devops_guru.types.anomaly_resource

    out: AnomalyResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.anomaly_resource._deserialize_json(item))
    return out
