"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateSourceUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplifygen3.types.zip_upload_request


class CreateSourceUploadRequest(TypedDict, closed=True):
    zip_upload: "capo_amplifygen3.types.zip_upload_request.ZipUploadRequest"
    """<p>The .zip file to upload as the source.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSourceUploadRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.zip_upload_request

    out["ZipUpload"] = capo_amplifygen3.types.zip_upload_request.serialize_json(
        value["zip_upload"]
    )
    return out


def deserialize_json(data: dict) -> CreateSourceUploadRequest:
    out: CreateSourceUploadRequest = {}  # type: ignore[typeddict-item]
    if data.get("ZipUpload") is not None:
        import capo_amplifygen3.types.zip_upload_request

        out["zip_upload"] = capo_amplifygen3.types.zip_upload_request.deserialize_json(
            data["ZipUpload"]
        )
    else:
        raise DeserializationError("CreateSourceUploadRequest.zip_upload required")
    return out
