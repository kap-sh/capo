"""Generated from Smithy shape ``com.amazonaws.geomaps#GetTileResponse``."""

from typing_extensions import NotRequired, TypedDict


class GetTileResponse(TypedDict, closed=True):
    blob: NotRequired["bytes"]
    """<p>The blob represents a vector tile in <code>mvt</code> or a raster tile in an image format.</p>"""
    content_type: NotRequired["str"]
    """<p>Header that represents the format of the response. The response returns the following as the HTTP body.</p>"""
    cache_control: NotRequired["str"]
    """<p>Header that instructs caching configuration for the client.</p>"""
    e_tag: NotRequired["str"]
    """<p>The pricing bucket for which the request is charged at.</p>"""
    pricing_bucket: "str"
    """<p>The pricing bucket for which the request is charged at.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTileResponse:
    out: GetTileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blob") is not None:
        import capo_geo_maps.types._prelude.blob

        out["blob"] = capo_geo_maps.types._prelude.blob._deserialize_json(data["Blob"])
    return out
