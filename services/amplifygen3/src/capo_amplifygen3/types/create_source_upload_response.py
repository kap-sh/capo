"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateSourceUploadResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.source_upload_id
    import capo_amplifygen3.types.zip_upload


class CreateSourceUploadResponse(TypedDict, closed=True):
    source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId"
    """<p>The ID of the source upload.</p>"""
    zip_upload: "capo_amplifygen3.types.zip_upload.ZipUpload"
    """<p>The upload details, including the presigned URL for uploading the .zip file.</p>"""
    upload_expires_at: "datetime.datetime"
    """<p>The time at which the upload expires. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSourceUploadResponse) -> dict:
    out: dict = {}
    out["SourceUploadId"] = value["source_upload_id"]
    import capo_amplifygen3.types.zip_upload

    out["ZipUpload"] = capo_amplifygen3.types.zip_upload.serialize_json(
        value["zip_upload"]
    )
    import capo_amplifygen3.types._prelude.timestamp

    out["UploadExpiresAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["upload_expires_at"]
    )
    return out


def deserialize_json(data: dict) -> CreateSourceUploadResponse:
    out: CreateSourceUploadResponse = {}  # type: ignore[typeddict-item]
    if data.get("SourceUploadId") is not None:
        out["source_upload_id"] = data["SourceUploadId"]
    else:
        out["source_upload_id"] = ""
    if data.get("ZipUpload") is not None:
        import capo_amplifygen3.types.zip_upload

        out["zip_upload"] = capo_amplifygen3.types.zip_upload.deserialize_json(
            data["ZipUpload"]
        )
    else:
        raise DeserializationError("CreateSourceUploadResponse.zip_upload required")
    if data.get("UploadExpiresAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["upload_expires_at"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["UploadExpiresAt"]
            )
        )
    else:
        import datetime

        out["upload_expires_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: CreateSourceUploadResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "zip_upload" in value:
        import capo_amplifygen3.types.zip_upload

        out["zip_upload"] = capo_amplifygen3.types.zip_upload.redact_sensitive(
            value["zip_upload"]
        )
    return out
