"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorAdditionalConfigurationResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.detector_additional_configuration_result

DetectorAdditionalConfigurationResults: TypeAlias = list[
    "capo_guardduty.types.detector_additional_configuration_result.DetectorAdditionalConfigurationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetectorAdditionalConfigurationResults:
    import capo_guardduty.types.detector_additional_configuration_result

    out: DetectorAdditionalConfigurationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.detector_additional_configuration_result._deserialize_json(
                item
            )
        )
    return out
