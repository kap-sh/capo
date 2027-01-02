"""Generated from Smithy shape ``com.amazonaws.guardduty#AnomalyUnusualBehaviorFeature``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.anomaly_object
    import capo_guardduty.types.string

AnomalyUnusualBehaviorFeature: TypeAlias = dict[
    "capo_guardduty.types.string.String",
    "capo_guardduty.types.anomaly_object.AnomalyObject",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalyUnusualBehaviorFeature:
    out: AnomalyUnusualBehaviorFeature = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_guardduty.types.anomaly_object

        out[key] = capo_guardduty.types.anomaly_object._deserialize_json(value)
    return out
