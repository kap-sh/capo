"""Generated from Smithy shape ``com.amazonaws.connect#SearchableRoutingCriteriaStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.searchable_agent_criteria_step


class SearchableRoutingCriteriaStep(TypedDict, closed=True):
    agent_criteria: NotRequired[
        "capo_connect.types.searchable_agent_criteria_step.SearchableAgentCriteriaStep"
    ]
    """<p>Agent matching the routing step of the routing criteria</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableRoutingCriteriaStep) -> dict:
    out: dict = {}
    if "agent_criteria" in value:
        import capo_connect.types.searchable_agent_criteria_step

        out["AgentCriteria"] = (
            capo_connect.types.searchable_agent_criteria_step._serialize_json(
                value["agent_criteria"]
            )
        )
    return out
