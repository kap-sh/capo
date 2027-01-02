"""Generated from Smithy shape ``com.amazonaws.guardduty#MemberFeaturesConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.feature_status
    import capo_guardduty.types.member_additional_configurations
    import capo_guardduty.types.org_feature


class MemberFeaturesConfiguration(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.org_feature.OrgFeature"]
    """<p>The name of the feature.</p>"""
    status: NotRequired["capo_guardduty.types.feature_status.FeatureStatus"]
    """<p>The status of the feature.</p>"""
    additional_configuration: NotRequired[
        "capo_guardduty.types.member_additional_configurations.MemberAdditionalConfigurations"
    ]
    """<p>Additional configuration of the feature for the member account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MemberFeaturesConfiguration) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_guardduty.types.org_feature

        out["name"] = capo_guardduty.types.org_feature._serialize_json(value["name"])
    if "status" in value:
        import capo_guardduty.types.feature_status

        out["status"] = capo_guardduty.types.feature_status._serialize_json(
            value["status"]
        )
    if "additional_configuration" in value:
        import capo_guardduty.types.member_additional_configurations

        out["additionalConfiguration"] = (
            capo_guardduty.types.member_additional_configurations._serialize_json(
                value["additional_configuration"]
            )
        )
    return out
