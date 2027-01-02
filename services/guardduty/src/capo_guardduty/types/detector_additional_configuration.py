"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorAdditionalConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.feature_additional_configuration
    import capo_guardduty.types.feature_status


class DetectorAdditionalConfiguration(TypedDict, closed=True):
    name: NotRequired[
        "capo_guardduty.types.feature_additional_configuration.FeatureAdditionalConfiguration"
    ]
    """<p>Name of the additional configuration.</p>"""
    status: NotRequired["capo_guardduty.types.feature_status.FeatureStatus"]
    """<p>Status of the additional configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DetectorAdditionalConfiguration) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_guardduty.types.feature_additional_configuration

        out["name"] = (
            capo_guardduty.types.feature_additional_configuration._serialize_json(
                value["name"]
            )
        )
    if "status" in value:
        import capo_guardduty.types.feature_status

        out["status"] = capo_guardduty.types.feature_status._serialize_json(
            value["status"]
        )
    return out
