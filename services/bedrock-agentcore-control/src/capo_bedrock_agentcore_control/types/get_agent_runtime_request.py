"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetAgentRuntimeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.agent_runtime_id
    import capo_bedrock_agentcore_control.types.agent_runtime_version


class GetAgentRuntimeRequest(TypedDict, closed=True):
    agent_runtime_id: (
        "capo_bedrock_agentcore_control.types.agent_runtime_id.AgentRuntimeId"
    )
    """<p>The unique identifier of the AgentCore Runtime to retrieve.</p>"""
    agent_runtime_version: NotRequired[
        "capo_bedrock_agentcore_control.types.agent_runtime_version.AgentRuntimeVersion"
    ]
    """<p>The version of the AgentCore Runtime to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgentRuntimeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAgentRuntimeRequest:
    out: GetAgentRuntimeRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentRuntimeId") is not None:
        out["agent_runtime_id"] = data["agentRuntimeId"]
    else:
        out["agent_runtime_id"] = ""
    if data.get("agentRuntimeVersion") is not None:
        out["agent_runtime_version"] = data["agentRuntimeVersion"]
    return out
