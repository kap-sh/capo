"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.control_status
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.related_requirements_list
    import capo_securityhub.types.severity_rating
    import capo_securityhub.types.timestamp


class StandardsControl(TypedDict, closed=True):
    standards_control_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the security standard control.</p>"""
    control_status: NotRequired["capo_securityhub.types.control_status.ControlStatus"]
    """<p>The current status of the security standard control. Indicates whether the control is enabled or disabled. Security Hub CSPM does not check against disabled controls.</p>"""
    disabled_reason: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The reason provided for the most recent change in status for the control.</p>"""
    control_status_updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time that the status of the security standard control was most recently updated.</p>"""
    control_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the security standard control.</p>"""
    title: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The title of the security standard control.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The longer description of the security standard control. Provides information about what the control is checking for.</p>"""
    remediation_url: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>A link to remediation information for the control in the Security Hub CSPM user documentation.</p>"""
    severity_rating: NotRequired[
        "capo_securityhub.types.severity_rating.SeverityRating"
    ]
    """<p>The severity of findings generated from this security standard control.</p> <p>The finding severity is based on an assessment of how easy it would be to compromise Amazon Web Services resources if the issue is detected.</p>"""
    related_requirements: NotRequired[
        "capo_securityhub.types.related_requirements_list.RelatedRequirementsList"
    ]
    """<p>The list of requirements that are related to this control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StandardsControl:
    out: StandardsControl = {}  # type: ignore[typeddict-item]
    if data.get("StandardsControlArn") is not None:
        out["standards_control_arn"] = data["StandardsControlArn"]
    if data.get("ControlStatus") is not None:
        import capo_securityhub.types.control_status

        out["control_status"] = capo_securityhub.types.control_status._deserialize_json(
            data["ControlStatus"]
        )
    if data.get("DisabledReason") is not None:
        out["disabled_reason"] = data["DisabledReason"]
    if data.get("ControlStatusUpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["control_status_updated_at"] = (
            capo_securityhub.types.timestamp._deserialize_json(
                data["ControlStatusUpdatedAt"]
            )
        )
    if data.get("ControlId") is not None:
        out["control_id"] = data["ControlId"]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RemediationUrl") is not None:
        out["remediation_url"] = data["RemediationUrl"]
    if data.get("SeverityRating") is not None:
        import capo_securityhub.types.severity_rating

        out["severity_rating"] = (
            capo_securityhub.types.severity_rating._deserialize_json(
                data["SeverityRating"]
            )
        )
    if data.get("RelatedRequirements") is not None:
        import capo_securityhub.types.related_requirements_list

        out["related_requirements"] = (
            capo_securityhub.types.related_requirements_list._deserialize_json(
                data["RelatedRequirements"]
            )
        )
    return out
