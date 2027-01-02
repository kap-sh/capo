"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Lens``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_description
    import capo_wellarchitected.types.lens_name
    import capo_wellarchitected.types.lens_owner
    import capo_wellarchitected.types.lens_version
    import capo_wellarchitected.types.share_invitation_id
    import capo_wellarchitected.types.tag_map


class Lens(TypedDict, closed=True):
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN of a lens.</p>"""
    lens_version: NotRequired["capo_wellarchitected.types.lens_version.LensVersion"]
    """<p>The version of a lens.</p>"""
    name: NotRequired["capo_wellarchitected.types.lens_name.LensName"]
    description: NotRequired[
        "capo_wellarchitected.types.lens_description.LensDescription"
    ]
    owner: NotRequired["capo_wellarchitected.types.lens_owner.LensOwner"]
    """<p>The Amazon Web Services account ID that owns the lens.</p>"""
    share_invitation_id: NotRequired[
        "capo_wellarchitected.types.share_invitation_id.ShareInvitationId"
    ]
    """<p>The ID assigned to the share invitation.</p>"""
    tags: NotRequired["capo_wellarchitected.types.tag_map.TagMap"]
    """<p>The tags assigned to the lens.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Lens:
    out: Lens = {}  # type: ignore[typeddict-item]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("LensVersion") is not None:
        out["lens_version"] = data["LensVersion"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("ShareInvitationId") is not None:
        out["share_invitation_id"] = data["ShareInvitationId"]
    if data.get("Tags") is not None:
        import capo_wellarchitected.types.tag_map

        out["tags"] = capo_wellarchitected.types.tag_map._deserialize_json(data["Tags"])
    return out
