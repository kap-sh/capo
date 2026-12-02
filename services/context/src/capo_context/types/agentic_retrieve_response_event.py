"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveResponseEvent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.answer


class AgenticRetrieveResponseEvent(TypedDict, closed=True):
    text: "capo_context.types.answer.Answer"
    """<p>The next chunk of the generated answer. Concatenate the <code>text</code> of every response event, in the order received, to get the complete answer, which the final <code>result</code> event also returns.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveResponseEvent) -> dict:
    out: dict = {}
    out["text"] = value["text"]
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveResponseEvent:
    out: AgenticRetrieveResponseEvent = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    else:
        out["text"] = ""
    return out


def redact_sensitive(value: AgenticRetrieveResponseEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
