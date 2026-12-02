"""Generated from Smithy shape ``com.amazonaws.assurance#ChatErrorEvent``."""

from typing_extensions import NotRequired, TypedDict


class ChatErrorEvent(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>The error message text.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatErrorEvent) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> ChatErrorEvent:
    out: ChatErrorEvent = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
