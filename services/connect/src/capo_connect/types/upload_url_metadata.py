"""Generated from Smithy shape ``com.amazonaws.connect#UploadUrlMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.iso8601_datetime
    import capo_connect.types.metadata_url
    import capo_connect.types.url_metadata_signed_headers


class UploadUrlMetadata(TypedDict, closed=True):
    url: NotRequired["capo_connect.types.metadata_url.MetadataUrl"]
    """<p>A pre-signed S3 URL that should be used for uploading the attached file. </p>"""
    url_expiry: NotRequired["capo_connect.types.iso8601_datetime.ISO8601Datetime"]
    """<p>The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: <code>yyyy-MM-ddThh:mm:ss.SSSZ</code>. For example, <code>2019-11-08T02:41:28.172Z</code>.</p>"""
    headers_to_include: NotRequired[
        "capo_connect.types.url_metadata_signed_headers.UrlMetadataSignedHeaders"
    ]
    """<p>A map of headers that should be provided when uploading the attached file. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UploadUrlMetadata:
    out: UploadUrlMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("UrlExpiry") is not None:
        out["url_expiry"] = data["UrlExpiry"]
    if data.get("HeadersToInclude") is not None:
        import capo_connect.types.url_metadata_signed_headers

        out["headers_to_include"] = (
            capo_connect.types.url_metadata_signed_headers._deserialize_json(
                data["HeadersToInclude"]
            )
        )
    return out
