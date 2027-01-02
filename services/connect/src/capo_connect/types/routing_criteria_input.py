"""Generated from Smithy shape ``com.amazonaws.connect#RoutingCriteriaInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.routing_criteria_input_steps


class RoutingCriteriaInput(TypedDict, closed=True):
    steps: NotRequired[
        "capo_connect.types.routing_criteria_input_steps.RoutingCriteriaInputSteps"
    ]
    """<p>When Connect Customer does not find an available agent meeting the requirements in a step for a given step duration, the routing criteria will move on to the next step sequentially until a join is completed with an agent. When all steps are exhausted, the contact will be offered to any agent in the queue.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingCriteriaInput) -> dict:
    out: dict = {}
    if "steps" in value:
        import capo_connect.types.routing_criteria_input_steps

        out["Steps"] = capo_connect.types.routing_criteria_input_steps._serialize_json(
            value["steps"]
        )
    return out
