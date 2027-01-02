"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultSharePointLocation``."""

from typing_extensions import NotRequired, TypedDict


class RetrievalResultSharePointLocation(TypedDict, closed=True):
    url: NotRequired["str"]
    """<p>The SharePoint site URL for the data source location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultSharePointLocation:
    out: RetrievalResultSharePointLocation = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
