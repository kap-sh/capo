"""Generated from Smithy shape ``com.amazonaws.geomaps#GetGlyphsResponse``."""

from typing_extensions import NotRequired, TypedDict


class GetGlyphsResponse(TypedDict, closed=True):
    blob: NotRequired["bytes"]
    """<p>The Glyph, as a binary blob.</p>"""
    content_type: NotRequired["str"]
    """<p>Header that represents the format of the response. The response returns the following as the HTTP body.</p>"""
    cache_control: NotRequired["str"]
    """<p>Header that instructs caching configuration for the client.</p>"""
    e_tag: NotRequired["str"]
    """<p>The glyph's Etag.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGlyphsResponse:
    out: GetGlyphsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blob") is not None:
        import capo_geo_maps.types._prelude.blob

        out["blob"] = capo_geo_maps.types._prelude.blob._deserialize_json(data["Blob"])
    return out
