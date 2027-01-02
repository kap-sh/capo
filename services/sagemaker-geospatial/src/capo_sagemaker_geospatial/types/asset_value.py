"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#AssetValue``."""

from typing_extensions import NotRequired, TypedDict


class AssetValue(TypedDict, closed=True):
    href: NotRequired["str"]
    """<p>Link to the asset object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetValue:
    out: AssetValue = {}  # type: ignore[typeddict-item]
    if data.get("Href") is not None:
        out["href"] = data["Href"]
    return out
