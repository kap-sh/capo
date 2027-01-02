"""Generated from Smithy shape ``com.amazonaws.guardduty#AnomalyProfileFeatureObjects``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.anomaly_object

AnomalyProfileFeatureObjects: TypeAlias = list[
    "capo_guardduty.types.anomaly_object.AnomalyObject"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnomalyProfileFeatureObjects:
    import capo_guardduty.types.anomaly_object

    out: AnomalyProfileFeatureObjects = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.anomaly_object._deserialize_json(item))
    return out
