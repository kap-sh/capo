"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FilePart``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.output_files


class FilePart(TypedDict, closed=True):
    files: NotRequired["capo_bedrock_agent_runtime.types.output_files.OutputFiles"]
    """<p>Files containing intermediate response for the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FilePart:
    out: FilePart = {}  # type: ignore[typeddict-item]
    if data.get("files") is not None:
        import capo_bedrock_agent_runtime.types.output_files

        out["files"] = capo_bedrock_agent_runtime.types.output_files._deserialize_json(
            data["files"]
        )
    return out


def _deserialize_event_json(message: Message) -> FilePart:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: FilePart = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: FilePart) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "files" in value:
        import capo_bedrock_agent_runtime.types.output_files

        out["files"] = capo_bedrock_agent_runtime.types.output_files._redact_sensitive(
            value["files"]
        )
    return out
