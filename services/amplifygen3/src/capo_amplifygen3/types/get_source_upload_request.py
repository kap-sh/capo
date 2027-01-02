"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetSourceUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.source_upload_id


class GetSourceUploadRequest(TypedDict, closed=True):
    source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId"
    """<p>The ID of the source upload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSourceUploadRequest) -> dict:
    out: dict = {}
    return out
