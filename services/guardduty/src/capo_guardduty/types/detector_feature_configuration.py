"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorFeatureConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_additional_configurations
    import capo_guardduty.types.detector_feature
    import capo_guardduty.types.feature_status


class DetectorFeatureConfiguration(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.detector_feature.DetectorFeature"]
    """<p>The name of the feature.</p>"""
    status: NotRequired["capo_guardduty.types.feature_status.FeatureStatus"]
    """<p>The status of the feature.</p>"""
    additional_configuration: NotRequired[
        "capo_guardduty.types.detector_additional_configurations.DetectorAdditionalConfigurations"
    ]
    """<p>Additional configuration for a resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DetectorFeatureConfiguration) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_guardduty.types.detector_feature

        out["name"] = capo_guardduty.types.detector_feature._serialize_json(
            value["name"]
        )
    if "status" in value:
        import capo_guardduty.types.feature_status

        out["status"] = capo_guardduty.types.feature_status._serialize_json(
            value["status"]
        )
    if "additional_configuration" in value:
        import capo_guardduty.types.detector_additional_configurations

        out["additionalConfiguration"] = (
            capo_guardduty.types.detector_additional_configurations._serialize_json(
                value["additional_configuration"]
            )
        )
    return out
