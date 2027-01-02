"""Generated from Smithy shape ``com.amazonaws.omics#AbortMultipartReadSetUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.sequence_store_id
    import capo_omics.types.upload_id


class AbortMultipartReadSetUploadRequest(TypedDict, closed=True):
    sequence_store_id: "capo_omics.types.sequence_store_id.SequenceStoreId"
    """<p>The sequence store ID for the store involved in the multipart upload.</p>"""
    upload_id: "capo_omics.types.upload_id.UploadId"
    """<p>The ID for the multipart upload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AbortMultipartReadSetUploadRequest) -> dict:
    out: dict = {}
    return out
