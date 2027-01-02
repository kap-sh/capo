"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CpuConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.agent_runtime_architecture


class CpuConfiguration(TypedDict, closed=True):
    architecture: "capo_bedrock_agentcore_control.types.agent_runtime_architecture.AgentRuntimeArchitecture"
    """<p>The CPU architecture for the AgentCore Runtime.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CpuConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.agent_runtime_architecture

    out["architecture"] = (
        capo_bedrock_agentcore_control.types.agent_runtime_architecture._serialize_json(
            value["architecture"]
        )
    )
    return out


def _deserialize_json(data: dict) -> CpuConfiguration:
    out: CpuConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("architecture") is not None:
        import capo_bedrock_agentcore_control.types.agent_runtime_architecture

        out["architecture"] = (
            capo_bedrock_agentcore_control.types.agent_runtime_architecture._deserialize_json(
                data["architecture"]
            )
        )
    else:
        import typing

        out["architecture"] = typing.cast(
            "capo_bedrock_agentcore_control.types.agent_runtime_architecture.AgentRuntimeArchitecture",
            "",
        )
    return out
