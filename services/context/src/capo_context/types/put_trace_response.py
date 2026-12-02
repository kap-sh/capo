"""Generated from Smithy shape ``com.amazonaws.context#PutTraceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.session_id


class PutTraceResponse(TypedDict, closed=True):
    session_id: "capo_context.types.session_id.SessionId"
    """<p>The session ID for the traces: the <code>sessionId</code> that you specified, or one that AWS Context generated if you omitted it. A successful response means that AWS Context stored every document. A failed call might leave some documents stored. To store the rest without duplicates, retry with the same <code>clientToken</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutTraceResponse) -> dict:
    out: dict = {}
    out["sessionId"] = value["session_id"]
    return out


def deserialize_cbor(data: dict) -> PutTraceResponse:
    out: PutTraceResponse = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    return out
