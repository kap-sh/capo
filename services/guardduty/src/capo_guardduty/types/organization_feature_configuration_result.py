"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationFeatureConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.org_feature
    import capo_guardduty.types.org_feature_status
    import capo_guardduty.types.organization_additional_configuration_results


class OrganizationFeatureConfigurationResult(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.org_feature.OrgFeature"]
    """<p>The name of the feature that is configured for the member accounts within the organization.</p>"""
    auto_enable: NotRequired["capo_guardduty.types.org_feature_status.OrgFeatureStatus"]
    """<p>Describes the status of the feature that is configured for the member accounts within the organization.</p> <ul> <li> <p> <code>NEW</code>: Indicates that when a new account joins the organization, they will have the feature enabled automatically. </p> </li> <li> <p> <code>ALL</code>: Indicates that all accounts in the organization have the feature enabled automatically. This includes <code>NEW</code> accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.</p> </li> <li> <p> <code>NONE</code>: Indicates that the feature will not be automatically enabled for any account in the organization. In this case, each account will be managed individually by the administrator.</p> </li> </ul>"""
    additional_configuration: NotRequired[
        "capo_guardduty.types.organization_additional_configuration_results.OrganizationAdditionalConfigurationResults"
    ]
    """<p>The additional configuration that is configured for the member accounts within the organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationFeatureConfigurationResult:
    out: OrganizationFeatureConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_guardduty.types.org_feature

        out["name"] = capo_guardduty.types.org_feature._deserialize_json(data["name"])
    if data.get("autoEnable") is not None:
        import capo_guardduty.types.org_feature_status

        out["auto_enable"] = capo_guardduty.types.org_feature_status._deserialize_json(
            data["autoEnable"]
        )
    if data.get("additionalConfiguration") is not None:
        import capo_guardduty.types.organization_additional_configuration_results

        out["additional_configuration"] = (
            capo_guardduty.types.organization_additional_configuration_results._deserialize_json(
                data["additionalConfiguration"]
            )
        )
    return out
