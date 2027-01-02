"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorFeatureConfigurationsResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.detector_feature_configuration_result

DetectorFeatureConfigurationsResults: TypeAlias = list[
    "capo_guardduty.types.detector_feature_configuration_result.DetectorFeatureConfigurationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetectorFeatureConfigurationsResults:
    import capo_guardduty.types.detector_feature_configuration_result

    out: DetectorFeatureConfigurationsResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.detector_feature_configuration_result._deserialize_json(
                item
            )
        )
    return out
