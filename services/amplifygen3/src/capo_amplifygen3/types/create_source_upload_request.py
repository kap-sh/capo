"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateSourceUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.zip_upload_request


class CreateSourceUploadRequest(TypedDict, closed=True):
    zip_upload: "capo_amplifygen3.types.zip_upload_request.ZipUploadRequest"
    """<p>The .zip file to upload as the source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSourceUploadRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.zip_upload_request

    out["ZipUpload"] = capo_amplifygen3.types.zip_upload_request._serialize_json(
        value["zip_upload"]
    )
    return out
