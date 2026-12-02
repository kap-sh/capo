"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ZipUpload``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.digest
    import capo_amplifygen3.types.presigned_url


class ZipUpload(TypedDict, closed=True):
    digest: "capo_amplifygen3.types.digest.Digest"
    """<p>The digest of the uploaded .zip file.</p>"""
    upload_url: "capo_amplifygen3.types.presigned_url.PresignedUrl"
    """<p>The presigned URL to upload the .zip file to.</p>"""
    url_expires_at: "datetime.datetime"
    """<p>The time at which the URL expires. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ZipUpload) -> dict:
    out: dict = {}
    out["Digest"] = value["digest"]
    out["UploadUrl"] = value["upload_url"]
    import capo_amplifygen3.types._prelude.timestamp

    out["UrlExpiresAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["url_expires_at"]
    )
    return out


def deserialize_json(data: dict) -> ZipUpload:
    out: ZipUpload = {}  # type: ignore[typeddict-item]
    if data.get("Digest") is not None:
        out["digest"] = data["Digest"]
    else:
        out["digest"] = ""
    if data.get("UploadUrl") is not None:
        out["upload_url"] = data["UploadUrl"]
    else:
        out["upload_url"] = ""
    if data.get("UrlExpiresAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["url_expires_at"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["UrlExpiresAt"]
            )
        )
    else:
        import datetime

        out["url_expires_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: ZipUpload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "upload_url" in value:
        out["upload_url"] = "*** Sensitive Data Redacted ***"
    return out
