"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#Resource``."""

from typing_extensions import NotRequired, TypedDict


class Resource(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The <code>scanName</code> of the scan that was run on the resource.</p>"""
    sub_resource_id: NotRequired["str"]
    """<p>The identifier for a section of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("subResourceId") is not None:
        out["sub_resource_id"] = data["subResourceId"]
    return out
