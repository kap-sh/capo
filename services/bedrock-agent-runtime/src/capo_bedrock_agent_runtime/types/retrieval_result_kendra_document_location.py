"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultKendraDocumentLocation``."""

from typing_extensions import NotRequired, TypedDict


class RetrievalResultKendraDocumentLocation(TypedDict, closed=True):
    uri: NotRequired["str"]
    """<p>The document's uri.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultKendraDocumentLocation:
    out: RetrievalResultKendraDocumentLocation = {}  # type: ignore[typeddict-item]
    if data.get("uri") is not None:
        out["uri"] = data["uri"]
    return out
