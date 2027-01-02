"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#AnomalyInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.anomaly_instance

AnomalyInstances: TypeAlias = list[
    "capo_codeguruprofiler.types.anomaly_instance.AnomalyInstance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnomalyInstances:
    import capo_codeguruprofiler.types.anomaly_instance

    out: AnomalyInstances = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguruprofiler.types.anomaly_instance._deserialize_json(item))
    return out
