"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteSourceUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.source_upload_id


class DeleteSourceUploadRequest(TypedDict, closed=True):
    source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId"
    """<p>The ID of the source upload.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteSourceUploadRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteSourceUploadRequest:
    out: DeleteSourceUploadRequest = {}  # type: ignore[typeddict-item]
    if data.get("SourceUploadId") is not None:
        out["source_upload_id"] = data["SourceUploadId"]
    else:
        out["source_upload_id"] = ""
    return out
