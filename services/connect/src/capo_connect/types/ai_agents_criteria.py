"""Generated from Smithy shape ``com.amazonaws.connect#AiAgentsCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.ai_agent_search_criteria_list


class AiAgentsCriteria(TypedDict, closed=True):
    criteria: NotRequired[
        "capo_connect.types.ai_agent_search_criteria_list.AiAgentSearchCriteriaList"
    ]
    """<p>The list of criteria based on AI Agent metadata.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AiAgentsCriteria) -> dict:
    out: dict = {}
    if "criteria" in value:
        import capo_connect.types.ai_agent_search_criteria_list

        out["Criteria"] = (
            capo_connect.types.ai_agent_search_criteria_list._serialize_json(
                value["criteria"]
            )
        )
    return out
