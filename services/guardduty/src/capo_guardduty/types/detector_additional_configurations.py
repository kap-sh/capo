"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorAdditionalConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.detector_additional_configuration

DetectorAdditionalConfigurations: TypeAlias = list[
    "capo_guardduty.types.detector_additional_configuration.DetectorAdditionalConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DetectorAdditionalConfigurations) -> list:
    import capo_guardduty.types.detector_additional_configuration

    out: list = []
    for item in value:
        out.append(
            capo_guardduty.types.detector_additional_configuration._serialize_json(item)
        )
    return out
