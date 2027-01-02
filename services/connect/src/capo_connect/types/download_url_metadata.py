"""Generated from Smithy shape ``com.amazonaws.connect#DownloadUrlMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.iso8601_datetime
    import capo_connect.types.metadata_url


class DownloadUrlMetadata(TypedDict, closed=True):
    url: NotRequired["capo_connect.types.metadata_url.MetadataUrl"]
    """<p>A pre-signed URL that should be used to download the attached file. </p>"""
    url_expiry: NotRequired["capo_connect.types.iso8601_datetime.ISO8601Datetime"]
    """<p>The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2019-11-08T02:41:28.172Z.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DownloadUrlMetadata:
    out: DownloadUrlMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("UrlExpiry") is not None:
        out["url_expiry"] = data["UrlExpiry"]
    return out
