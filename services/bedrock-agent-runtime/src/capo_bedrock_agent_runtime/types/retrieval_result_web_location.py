"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultWebLocation``."""

from typing_extensions import NotRequired, TypedDict


class RetrievalResultWebLocation(TypedDict, closed=True):
    url: NotRequired["str"]
    """<p>The web URL/URLs for the data source location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultWebLocation:
    out: RetrievalResultWebLocation = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
