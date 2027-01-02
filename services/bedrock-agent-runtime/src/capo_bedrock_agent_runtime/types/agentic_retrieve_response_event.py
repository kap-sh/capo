"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveResponseEvent``."""

import json

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message


class AgenticRetrieveResponseEvent(TypedDict, closed=True):
    text: "str"
    """<p>The generated text chunk.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgenticRetrieveResponseEvent:
    out: AgenticRetrieveResponseEvent = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    else:
        out["text"] = ""
    return out


def _deserialize_event_json(message: Message) -> AgenticRetrieveResponseEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: AgenticRetrieveResponseEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
