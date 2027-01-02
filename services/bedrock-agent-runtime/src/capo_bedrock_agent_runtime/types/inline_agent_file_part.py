"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InlineAgentFilePart``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.output_files


class InlineAgentFilePart(TypedDict, closed=True):
    files: NotRequired["capo_bedrock_agent_runtime.types.output_files.OutputFiles"]
    """<p>Files containing intermediate response for the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InlineAgentFilePart:
    out: InlineAgentFilePart = {}  # type: ignore[typeddict-item]
    if data.get("files") is not None:
        import capo_bedrock_agent_runtime.types.output_files

        out["files"] = capo_bedrock_agent_runtime.types.output_files._deserialize_json(
            data["files"]
        )
    return out


def _deserialize_event_json(message: Message) -> InlineAgentFilePart:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InlineAgentFilePart = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: InlineAgentFilePart) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "files" in value:
        import capo_bedrock_agent_runtime.types.output_files

        out["files"] = capo_bedrock_agent_runtime.types.output_files._redact_sensitive(
            value["files"]
        )
    return out
