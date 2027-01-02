"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetAgentSpacesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id_list
    import capo_securityagent.types.agent_space_list


class BatchGetAgentSpacesOutput(TypedDict, closed=True):
    agent_spaces: NotRequired[
        "capo_securityagent.types.agent_space_list.AgentSpaceList"
    ]
    """<p>The list of agent spaces that were found.</p>"""
    not_found: NotRequired[
        "capo_securityagent.types.agent_space_id_list.AgentSpaceIdList"
    ]
    """<p>The list of agent space identifiers that were not found.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetAgentSpacesOutput:
    out: BatchGetAgentSpacesOutput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaces") is not None:
        import capo_securityagent.types.agent_space_list

        out["agent_spaces"] = (
            capo_securityagent.types.agent_space_list._deserialize_json(
                data["agentSpaces"]
            )
        )
    if data.get("notFound") is not None:
        import capo_securityagent.types.agent_space_id_list

        out["not_found"] = (
            capo_securityagent.types.agent_space_id_list._deserialize_json(
                data["notFound"]
            )
        )
    return out
