"""Generated from Smithy shape ``com.amazonaws.guardduty#AnomalyProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.anomaly_profile_features
    import capo_guardduty.types.string

AnomalyProfiles: TypeAlias = dict[
    "capo_guardduty.types.string.String",
    "capo_guardduty.types.anomaly_profile_features.AnomalyProfileFeatures",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalyProfiles:
    out: AnomalyProfiles = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_guardduty.types.anomaly_profile_features

        out[key] = capo_guardduty.types.anomaly_profile_features._deserialize_json(
            value
        )
    return out
