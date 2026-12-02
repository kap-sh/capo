"""Generated from Smithy shape ``com.amazonaws.assurance#SessionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.agent_session_id


class SessionDetail(TypedDict, closed=True):
    session_id: "capo_assurance.types.agent_session_id.AgentSessionId"
    """<p>The ID of the session, as reported by Amazon Bedrock AgentCore Runtime.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SessionDetail) -> dict:
    out: dict = {}
    out["sessionId"] = value["session_id"]
    return out


def deserialize_cbor(data: dict) -> SessionDetail:
    out: SessionDetail = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    return out
