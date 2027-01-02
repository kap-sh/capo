"""Generated from Smithy shape ``com.amazonaws.glue#DeleteAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.asset_id
    import capo_glue.types.attachment_name
    import capo_glue.types.item_id
    import capo_glue.types.iterable_form_name


class DeleteAttachmentResponse(TypedDict, closed=True):
    asset_id: NotRequired["capo_glue.types.asset_id.AssetId"]
    """<p>The unique identifier of the asset.</p>"""
    iterable_form_name: NotRequired[
        "capo_glue.types.iterable_form_name.IterableFormName"
    ]
    """<p>The name of the iterable form, if the deletion targets an item.</p>"""
    item_id: NotRequired["capo_glue.types.item_id.ItemId"]
    """<p>The identifier of the item within the iterable form, if applicable.</p>"""
    attachment_name: NotRequired["capo_glue.types.attachment_name.AttachmentName"]
    """<p>The name of the attachment that was deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteAttachmentResponse:
    out: DeleteAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssetId") is not None:
        out["asset_id"] = data["AssetId"]
    if data.get("IterableFormName") is not None:
        out["iterable_form_name"] = data["IterableFormName"]
    if data.get("ItemId") is not None:
        out["item_id"] = data["ItemId"]
    if data.get("AttachmentName") is not None:
        out["attachment_name"] = data["AttachmentName"]
    return out
