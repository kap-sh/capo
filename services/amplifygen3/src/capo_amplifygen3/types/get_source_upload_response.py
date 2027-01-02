"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetSourceUploadResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.size_in_bytes
    import capo_amplifygen3.types.source_upload_id
    import capo_amplifygen3.types.zip_upload


class GetSourceUploadResponse(TypedDict, closed=True):
    source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId"
    """<p>The ID of the source upload.</p>"""
    zip_upload: "capo_amplifygen3.types.zip_upload.ZipUpload"
    """<p>The .zip file upload information.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the source upload was created. The value is in ISO-8601 format.</p>"""
    upload_expires_at: "datetime.datetime"
    """<p>The time at which the upload expires. The value is in ISO-8601 format.</p>"""
    size_in_bytes: "capo_amplifygen3.types.size_in_bytes.SizeInBytes"
    """<p>The size of the source upload, in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSourceUploadResponse:
    out: GetSourceUploadResponse = {}  # type: ignore[typeddict-item]
    if data.get("SourceUploadId") is not None:
        out["source_upload_id"] = data["SourceUploadId"]
    else:
        out["source_upload_id"] = ""
    if data.get("ZipUpload") is not None:
        import capo_amplifygen3.types.zip_upload

        out["zip_upload"] = capo_amplifygen3.types.zip_upload._deserialize_json(
            data["ZipUpload"]
        )
    else:
        raise DeserializationError("GetSourceUploadResponse.zip_upload required")
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UploadExpiresAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["upload_expires_at"] = (
            capo_amplifygen3.types._prelude.timestamp._deserialize_json(
                data["UploadExpiresAt"]
            )
        )
    else:
        import datetime

        out["upload_expires_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("SizeInBytes") is not None:
        out["size_in_bytes"] = data["SizeInBytes"]
    else:
        out["size_in_bytes"] = 0
    return out


def _redact_sensitive(value: GetSourceUploadResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "zip_upload" in value:
        import capo_amplifygen3.types.zip_upload

        out["zip_upload"] = capo_amplifygen3.types.zip_upload._redact_sensitive(
            value["zip_upload"]
        )
    return out
