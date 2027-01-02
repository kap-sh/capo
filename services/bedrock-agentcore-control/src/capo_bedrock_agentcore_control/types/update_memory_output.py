"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdateMemoryOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.memory


class UpdateMemoryOutput(TypedDict, closed=True):
    memory: NotRequired["capo_bedrock_agentcore_control.types.memory.Memory"]
    """<p>The updated AgentCore Memory resource details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateMemoryOutput:
    out: UpdateMemoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("memory") is not None:
        import capo_bedrock_agentcore_control.types.memory

        out["memory"] = capo_bedrock_agentcore_control.types.memory._deserialize_json(
            data["memory"]
        )
    return out


def _redact_sensitive(value: UpdateMemoryOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "memory" in value:
        import capo_bedrock_agentcore_control.types.memory

        out["memory"] = capo_bedrock_agentcore_control.types.memory._redact_sensitive(
            value["memory"]
        )
    return out
