"""Generated from Smithy shape ``com.amazonaws.guardduty#FetchDetectorFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.investigation_detector_feature_configuration

FetchDetectorFeatures: TypeAlias = list[
    "capo_guardduty.types.investigation_detector_feature_configuration.InvestigationDetectorFeatureConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FetchDetectorFeatures:
    import capo_guardduty.types.investigation_detector_feature_configuration

    out: FetchDetectorFeatures = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.investigation_detector_feature_configuration._deserialize_json(
                item
            )
        )
    return out
