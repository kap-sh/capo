"""Generated from Smithy shape ``com.amazonaws.groundstation#RegisterAgentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.agent_details
    import capo_groundstation.types.discovery_data
    import capo_groundstation.types.tags_map


class RegisterAgentRequest(TypedDict, closed=True):
    discovery_data: "capo_groundstation.types.discovery_data.DiscoveryData"
    """<p>Data for associating an agent with the capabilities it is managing.</p>"""
    agent_details: "capo_groundstation.types.agent_details.AgentDetails"
    """<p>Detailed information about the agent being registered.</p>"""
    tags: NotRequired["capo_groundstation.types.tags_map.TagsMap"]
    """<p>Tags assigned to an <code>Agent</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterAgentRequest) -> dict:
    out: dict = {}
    import capo_groundstation.types.discovery_data

    out["discoveryData"] = capo_groundstation.types.discovery_data._serialize_json(
        value["discovery_data"]
    )
    import capo_groundstation.types.agent_details

    out["agentDetails"] = capo_groundstation.types.agent_details._serialize_json(
        value["agent_details"]
    )
    if "tags" in value:
        import capo_groundstation.types.tags_map

        out["tags"] = capo_groundstation.types.tags_map._serialize_json(value["tags"])
    return out
