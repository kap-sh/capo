"""Generated from Smithy shape ``com.amazonaws.omics#ShareDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.creation_time
    import capo_omics.types.share_name
    import capo_omics.types.share_status
    import capo_omics.types.status_message
    import capo_omics.types.update_time


class ShareDetails(TypedDict, closed=True):
    share_id: NotRequired["str"]
    """<p>The ID of the resource share.</p>"""
    resource_arn: NotRequired["str"]
    """<p>The Arn of the shared resource. </p>"""
    resource_id: NotRequired["str"]
    """<p>The ID of the shared resource. </p>"""
    principal_subscriber: NotRequired["str"]
    """<p>The principal subscriber is the account that is sharing the resource.</p>"""
    owner_id: NotRequired["str"]
    """<p>The account ID for the data owner. The owner creates the resource share.</p>"""
    status: NotRequired["capo_omics.types.share_status.ShareStatus"]
    """<p>The status of the share.</p>"""
    status_message: NotRequired["capo_omics.types.status_message.StatusMessage"]
    """<p>The status message for a resource share. It provides additional details about the share status.</p>"""
    share_name: NotRequired["capo_omics.types.share_name.ShareName"]
    """<p>The name of the resource share.</p>"""
    creation_time: NotRequired["capo_omics.types.creation_time.CreationTime"]
    """<p>The timestamp of when the resource share was created.</p>"""
    update_time: NotRequired["capo_omics.types.update_time.UpdateTime"]
    """<p>The timestamp of the resource share update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ShareDetails:
    out: ShareDetails = {}  # type: ignore[typeddict-item]
    if data.get("shareId") is not None:
        out["share_id"] = data["shareId"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("principalSubscriber") is not None:
        out["principal_subscriber"] = data["principalSubscriber"]
    if data.get("ownerId") is not None:
        out["owner_id"] = data["ownerId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("shareName") is not None:
        out["share_name"] = data["shareName"]
    if data.get("creationTime") is not None:
        import capo_omics.types.creation_time

        out["creation_time"] = capo_omics.types.creation_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("updateTime") is not None:
        import capo_omics.types.update_time

        out["update_time"] = capo_omics.types.update_time._deserialize_json(
            data["updateTime"]
        )
    return out
