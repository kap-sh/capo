"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RawResponse``."""

from typing_extensions import NotRequired, TypedDict


class RawResponse(TypedDict, closed=True):
    content: NotRequired["str"]
    """<p>The foundation model's raw output content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RawResponse:
    out: RawResponse = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        out["content"] = data["content"]
    return out
