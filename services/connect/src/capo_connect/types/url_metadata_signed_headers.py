"""Generated from Smithy shape ``com.amazonaws.connect#UrlMetadataSignedHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.url_metadata_signed_headers_key
    import capo_connect.types.url_metadata_signed_headers_value

UrlMetadataSignedHeaders: TypeAlias = dict[
    "capo_connect.types.url_metadata_signed_headers_key.UrlMetadataSignedHeadersKey",
    "capo_connect.types.url_metadata_signed_headers_value.UrlMetadataSignedHeadersValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UrlMetadataSignedHeaders:
    out: UrlMetadataSignedHeaders = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
