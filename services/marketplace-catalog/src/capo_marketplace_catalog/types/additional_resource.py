"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AdditionalResource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resource_text
    import capo_marketplace_catalog.types.resource_type
    import capo_marketplace_catalog.types.resource_url


class AdditionalResource(TypedDict, closed=True):
    type: "capo_marketplace_catalog.types.resource_type.ResourceType"
    """<p>The type of the resource. Currently, the only value that the service returns is <code>Link</code>.</p>"""
    text: "capo_marketplace_catalog.types.resource_text.ResourceText"
    """<p>The text to display for the resource.</p>"""
    url: "capo_marketplace_catalog.types.resource_url.ResourceUrl"
    """<p>The URL of the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AdditionalResource) -> dict:
    out: dict = {}
    out["Type"] = value["type"]
    out["Text"] = value["text"]
    out["Url"] = value["url"]
    return out


def deserialize_json(data: dict) -> AdditionalResource:
    out: AdditionalResource = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    else:
        out["type"] = ""
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    else:
        out["text"] = ""
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    else:
        out["url"] = ""
    return out
