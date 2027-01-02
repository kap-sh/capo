"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteSourceUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.source_upload_id


class DeleteSourceUploadRequest(TypedDict, closed=True):
    source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId"
    """<p>The ID of the source upload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSourceUploadRequest) -> dict:
    out: dict = {}
    return out
