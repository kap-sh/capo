"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsControlAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.association_status
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.related_requirements_list
    import capo_securityhub.types.timestamp


class StandardsControlAssociationSummary(TypedDict, closed=True):
    standards_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Resource Name (ARN) of a standard. </p>"""
    security_control_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> A unique standard-agnostic identifier for a control. Values for this field typically consist of an Amazon Web Services service and a number, such as APIGateway.5. This field doesn't reference a specific standard. </p>"""
    security_control_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The ARN of a control, such as <code>arn:aws:securityhub:eu-central-1:123456789012:security-control/S3.1</code>. This parameter doesn't mention a specific standard. </p>"""
    association_status: NotRequired[
        "capo_securityhub.types.association_status.AssociationStatus"
    ]
    """<p> The enablement status of a control in a specific standard. </p>"""
    related_requirements: NotRequired[
        "capo_securityhub.types.related_requirements_list.RelatedRequirementsList"
    ]
    """<p> The requirement that underlies this control in the compliance framework related to the standard. </p>"""
    updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The last time that a control's enablement status in a specified standard was updated.</p>"""
    updated_reason: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The reason for updating a control's enablement status in a specified standard.</p>"""
    standards_control_title: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The title of a control. </p>"""
    standards_control_description: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The description of a control. This typically summarizes how Security Hub CSPM evaluates the control and the conditions under which it produces a failed finding. The parameter may reference a specific standard. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StandardsControlAssociationSummary:
    out: StandardsControlAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("StandardsArn") is not None:
        out["standards_arn"] = data["StandardsArn"]
    if data.get("SecurityControlId") is not None:
        out["security_control_id"] = data["SecurityControlId"]
    if data.get("SecurityControlArn") is not None:
        out["security_control_arn"] = data["SecurityControlArn"]
    if data.get("AssociationStatus") is not None:
        import capo_securityhub.types.association_status

        out["association_status"] = (
            capo_securityhub.types.association_status._deserialize_json(
                data["AssociationStatus"]
            )
        )
    if data.get("RelatedRequirements") is not None:
        import capo_securityhub.types.related_requirements_list

        out["related_requirements"] = (
            capo_securityhub.types.related_requirements_list._deserialize_json(
                data["RelatedRequirements"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["updated_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("UpdatedReason") is not None:
        out["updated_reason"] = data["UpdatedReason"]
    if data.get("StandardsControlTitle") is not None:
        out["standards_control_title"] = data["StandardsControlTitle"]
    if data.get("StandardsControlDescription") is not None:
        out["standards_control_description"] = data["StandardsControlDescription"]
    return out
