"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#Anomalies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.anomaly

Anomalies: TypeAlias = list["capo_codeguruprofiler.types.anomaly.Anomaly"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Anomalies:
    import capo_codeguruprofiler.types.anomaly

    out: Anomalies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguruprofiler.types.anomaly._deserialize_json(item))
    return out
