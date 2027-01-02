"""Generated from Smithy shape ``com.amazonaws.omics#DeleteShareResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.share_status


class DeleteShareResponse(TypedDict, closed=True):
    status: NotRequired["capo_omics.types.share_status.ShareStatus"]
    """<p>The status of the share being deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteShareResponse:
    out: DeleteShareResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
