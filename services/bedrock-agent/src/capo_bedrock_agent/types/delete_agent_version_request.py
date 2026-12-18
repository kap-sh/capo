"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DeleteAgentVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.id
    import capo_bedrock_agent.types.numerical_version


class DeleteAgentVersionRequest(TypedDict, closed=True):
    agent_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the agent that the version belongs to.</p>"""
    agent_version: "capo_bedrock_agent.types.numerical_version.NumericalVersion"
    """<p>The version of the agent to delete.</p>"""
    skip_resource_in_use_check: NotRequired["bool"]
    """<p>By default, this value is <code>false</code> and deletion is stopped if the resource is in use. If you set it to <code>true</code>, the resource will be deleted even if the resource is in use.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAgentVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAgentVersionRequest:
    out: DeleteAgentVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    else:
        out["agent_id"] = ""
    if data.get("agentVersion") is not None:
        out["agent_version"] = data["agentVersion"]
    else:
        out["agent_version"] = ""
    if data.get("skipResourceInUseCheck") is not None:
        out["skip_resource_in_use_check"] = data["skipResourceInUseCheck"]
    return out
