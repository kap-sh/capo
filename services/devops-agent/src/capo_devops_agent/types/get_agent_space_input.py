"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetAgentSpaceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_id
    import capo_devops_agent.types.included_data


class GetAgentSpaceInput(TypedDict, closed=True):
    agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the AgentSpace</p>"""
    included_data: NotRequired["capo_devops_agent.types.included_data.IncludedData"]
    """<p>How much data to include in the response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgentSpaceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAgentSpaceInput:
    out: GetAgentSpaceInput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("includedData") is not None:
        import capo_devops_agent.types.included_data

        out["included_data"] = capo_devops_agent.types.included_data.deserialize_json(
            data["includedData"]
        )
    return out
