"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ShareInvitation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.share_invitation_id
    import capo_wellarchitected.types.share_resource_type
    import capo_wellarchitected.types.template_arn
    import capo_wellarchitected.types.workload_id


class ShareInvitation(TypedDict, closed=True):
    share_invitation_id: NotRequired[
        "capo_wellarchitected.types.share_invitation_id.ShareInvitationId"
    ]
    """<p>The ID assigned to the share invitation.</p>"""
    share_resource_type: NotRequired[
        "capo_wellarchitected.types.share_resource_type.ShareResourceType"
    ]
    """<p>The resource type of the share invitation.</p>"""
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    profile_arn: NotRequired["capo_wellarchitected.types.profile_arn.ProfileArn"]
    """<p>The profile ARN.</p>"""
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ShareInvitation:
    out: ShareInvitation = {}  # type: ignore[typeddict-item]
    if data.get("ShareInvitationId") is not None:
        out["share_invitation_id"] = data["ShareInvitationId"]
    if data.get("ShareResourceType") is not None:
        import capo_wellarchitected.types.share_resource_type

        out["share_resource_type"] = (
            capo_wellarchitected.types.share_resource_type._deserialize_json(
                data["ShareResourceType"]
            )
        )
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    return out
