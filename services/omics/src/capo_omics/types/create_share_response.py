"""Generated from Smithy shape ``com.amazonaws.omics#CreateShareResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.share_name
    import capo_omics.types.share_status


class CreateShareResponse(TypedDict, closed=True):
    share_id: NotRequired["str"]
    """<p>The ID that HealthOmics generates for the share.</p>"""
    status: NotRequired["capo_omics.types.share_status.ShareStatus"]
    """<p>The status of the share.</p>"""
    share_name: NotRequired["capo_omics.types.share_name.ShareName"]
    """<p>The name of the share.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateShareResponse:
    out: CreateShareResponse = {}  # type: ignore[typeddict-item]
    if data.get("shareId") is not None:
        out["share_id"] = data["shareId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("shareName") is not None:
        out["share_name"] = data["shareName"]
    return out
