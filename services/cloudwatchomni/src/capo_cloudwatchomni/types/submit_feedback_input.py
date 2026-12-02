"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SubmitFeedbackInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.feedback_text


class SubmitFeedbackInput(TypedDict, closed=True):
    text: "capo_cloudwatchomni.types.feedback_text.FeedbackText"
    """The feedback to record, as free text — what was helpful, wrong, or missing. A request that omits it, or whose value is only whitespace, returns a ValidationException."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SubmitFeedbackInput) -> dict:
    out: dict = {}
    out["text"] = value["text"]
    return out


def deserialize_cbor(data: dict) -> SubmitFeedbackInput:
    out: SubmitFeedbackInput = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    else:
        out["text"] = ""
    return out


def redact_sensitive(value: SubmitFeedbackInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
