"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ShareInvitationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_name
    import capo_wellarchitected.types.permission_type
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.profile_name
    import capo_wellarchitected.types.share_invitation_id
    import capo_wellarchitected.types.share_resource_type
    import capo_wellarchitected.types.shared_with
    import capo_wellarchitected.types.template_arn
    import capo_wellarchitected.types.template_name
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_name


class ShareInvitationSummary(TypedDict, closed=True):
    share_invitation_id: NotRequired[
        "capo_wellarchitected.types.share_invitation_id.ShareInvitationId"
    ]
    """<p>The ID assigned to the share invitation.</p>"""
    shared_by: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    shared_with: NotRequired["capo_wellarchitected.types.shared_with.SharedWith"]
    permission_type: NotRequired[
        "capo_wellarchitected.types.permission_type.PermissionType"
    ]
    share_resource_type: NotRequired[
        "capo_wellarchitected.types.share_resource_type.ShareResourceType"
    ]
    """<p>The resource type of the share invitation.</p>"""
    workload_name: NotRequired["capo_wellarchitected.types.workload_name.WorkloadName"]
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    lens_name: NotRequired["capo_wellarchitected.types.lens_name.LensName"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    profile_name: NotRequired["capo_wellarchitected.types.profile_name.ProfileName"]
    """<p>The profile name.</p>"""
    profile_arn: NotRequired["capo_wellarchitected.types.profile_arn.ProfileArn"]
    """<p>The profile ARN.</p>"""
    template_name: NotRequired["capo_wellarchitected.types.template_name.TemplateName"]
    """<p>The name of the review template.</p>"""
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ShareInvitationSummary:
    out: ShareInvitationSummary = {}  # type: ignore[typeddict-item]
    if data.get("ShareInvitationId") is not None:
        out["share_invitation_id"] = data["ShareInvitationId"]
    if data.get("SharedBy") is not None:
        out["shared_by"] = data["SharedBy"]
    if data.get("SharedWith") is not None:
        out["shared_with"] = data["SharedWith"]
    if data.get("PermissionType") is not None:
        import capo_wellarchitected.types.permission_type

        out["permission_type"] = (
            capo_wellarchitected.types.permission_type._deserialize_json(
                data["PermissionType"]
            )
        )
    if data.get("ShareResourceType") is not None:
        import capo_wellarchitected.types.share_resource_type

        out["share_resource_type"] = (
            capo_wellarchitected.types.share_resource_type._deserialize_json(
                data["ShareResourceType"]
            )
        )
    if data.get("WorkloadName") is not None:
        out["workload_name"] = data["WorkloadName"]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("LensName") is not None:
        out["lens_name"] = data["LensName"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("ProfileName") is not None:
        out["profile_name"] = data["ProfileName"]
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    return out
