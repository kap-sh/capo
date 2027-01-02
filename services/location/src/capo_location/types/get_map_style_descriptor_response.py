"""Generated from Smithy shape ``com.amazonaws.location#GetMapStyleDescriptorResponse``."""

from typing_extensions import NotRequired, TypedDict


class GetMapStyleDescriptorResponse(TypedDict, closed=True):
    blob: NotRequired["bytes"]
    """<p>Contains the body of the style descriptor.</p>"""
    content_type: NotRequired["str"]
    """<p>The style descriptor's content type. For example, <code>application/json</code>.</p>"""
    cache_control: NotRequired["str"]
    """<p>The HTTP Cache-Control directive for the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMapStyleDescriptorResponse:
    out: GetMapStyleDescriptorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blob") is not None:
        import capo_location.types._prelude.blob

        out["blob"] = capo_location.types._prelude.blob._deserialize_json(data["Blob"])
    return out
