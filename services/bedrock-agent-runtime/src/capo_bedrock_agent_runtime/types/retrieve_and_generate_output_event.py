"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrieveAndGenerateOutputEvent``."""

import json

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message


class RetrieveAndGenerateOutputEvent(TypedDict, closed=True):
    text: "str"
    """<p>A text response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrieveAndGenerateOutputEvent:
    out: RetrieveAndGenerateOutputEvent = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    else:
        out["text"] = ""
    return out


def _deserialize_event_json(message: Message) -> RetrieveAndGenerateOutputEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: RetrieveAndGenerateOutputEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
