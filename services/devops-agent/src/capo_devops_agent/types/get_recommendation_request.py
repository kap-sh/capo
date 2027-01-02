"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetRecommendationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.resource_id


class GetRecommendationRequest(TypedDict, closed=True):
    agent_space_id: (
        "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier"
    )
    """<p>The unique identifier for the agent space containing the recommendation</p>"""
    recommendation_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>The unique identifier for the recommendation to retrieve</p>"""
    recommendation_version: NotRequired["int"]
    """<p>Specific version of the recommendation to retrieve. If not specified, returns the latest version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRecommendationRequest) -> dict:
    out: dict = {}
    return out
