"""Generated from Smithy shape ``com.amazonaws.guardduty#AnomalyProfileFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.anomaly_profile_feature_objects
    import capo_guardduty.types.string

AnomalyProfileFeatures: TypeAlias = dict[
    "capo_guardduty.types.string.String",
    "capo_guardduty.types.anomaly_profile_feature_objects.AnomalyProfileFeatureObjects",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalyProfileFeatures:
    out: AnomalyProfileFeatures = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_guardduty.types.anomaly_profile_feature_objects

        out[key] = (
            capo_guardduty.types.anomaly_profile_feature_objects._deserialize_json(
                value
            )
        )
    return out
