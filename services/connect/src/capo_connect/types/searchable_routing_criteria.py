"""Generated from Smithy shape ``com.amazonaws.connect#SearchableRoutingCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.searchable_routing_criteria_step_list


class SearchableRoutingCriteria(TypedDict, closed=True):
    steps: NotRequired[
        "capo_connect.types.searchable_routing_criteria_step_list.SearchableRoutingCriteriaStepList"
    ]
    """<p>The list of Routing criteria steps of the contact routing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableRoutingCriteria) -> dict:
    out: dict = {}
    if "steps" in value:
        import capo_connect.types.searchable_routing_criteria_step_list

        out["Steps"] = (
            capo_connect.types.searchable_routing_criteria_step_list._serialize_json(
                value["steps"]
            )
        )
    return out
