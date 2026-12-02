"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveWarning``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.trace_message


class AgenticRetrieveWarning(TypedDict, closed=True):
    message: "capo_context.types.trace_message.TraceMessage"
    """<p>A description of the problem. The step continued despite it.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveWarning) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveWarning:
    out: AgenticRetrieveWarning = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


def redact_sensitive(value: AgenticRetrieveWarning) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
