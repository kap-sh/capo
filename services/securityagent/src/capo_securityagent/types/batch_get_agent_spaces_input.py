"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetAgentSpacesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id_list


class BatchGetAgentSpacesInput(TypedDict, closed=True):
    agent_space_ids: "capo_securityagent.types.agent_space_id_list.AgentSpaceIdList"
    """<p>The list of agent space identifiers to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetAgentSpacesInput) -> dict:
    out: dict = {}
    import capo_securityagent.types.agent_space_id_list

    out["agentSpaceIds"] = capo_securityagent.types.agent_space_id_list._serialize_json(
        value["agent_space_ids"]
    )
    return out
