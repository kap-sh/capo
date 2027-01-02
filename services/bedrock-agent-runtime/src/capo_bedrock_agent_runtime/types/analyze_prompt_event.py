"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AnalyzePromptEvent``."""

import json

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message


class AnalyzePromptEvent(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>A message describing the analysis of the prompt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyzePromptEvent:
    out: AnalyzePromptEvent = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


def _deserialize_event_json(message: Message) -> AnalyzePromptEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: AnalyzePromptEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
