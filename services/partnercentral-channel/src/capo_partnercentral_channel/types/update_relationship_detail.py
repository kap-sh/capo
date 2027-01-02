"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#UpdateRelationshipDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.relationship_display_name
    import capo_partnercentral_channel.types.relationship_id
    import capo_partnercentral_channel.types.revision


class UpdateRelationshipDetail(TypedDict, closed=True):
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the updated relationship.</p>"""
    id: NotRequired["capo_partnercentral_channel.types.relationship_id.RelationshipId"]
    """<p>The unique identifier of the updated relationship.</p>"""
    revision: NotRequired["capo_partnercentral_channel.types.revision.Revision"]
    """<p>The new revision number of the relationship.</p>"""
    display_name: NotRequired[
        "capo_partnercentral_channel.types.relationship_display_name.RelationshipDisplayName"
    ]
    """<p>The updated display name of the relationship.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateRelationshipDetail:
    out: UpdateRelationshipDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    return out
