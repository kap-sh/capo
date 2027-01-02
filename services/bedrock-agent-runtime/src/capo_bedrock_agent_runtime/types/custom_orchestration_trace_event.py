"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#CustomOrchestrationTraceEvent``."""

from typing_extensions import NotRequired, TypedDict


class CustomOrchestrationTraceEvent(TypedDict, closed=True):
    text: NotRequired["str"]
    """<p> The text that prompted the event at this step. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomOrchestrationTraceEvent:
    out: CustomOrchestrationTraceEvent = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    return out
