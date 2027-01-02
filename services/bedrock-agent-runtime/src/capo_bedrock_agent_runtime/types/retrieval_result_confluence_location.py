"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultConfluenceLocation``."""

from typing_extensions import NotRequired, TypedDict


class RetrievalResultConfluenceLocation(TypedDict, closed=True):
    url: NotRequired["str"]
    """<p>The Confluence host URL for the data source location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultConfluenceLocation:
    out: RetrievalResultConfluenceLocation = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
