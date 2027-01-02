"""Generated from Smithy shape ``com.amazonaws.connect#RoutingCriteriaInputSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_criteria_input_step

RoutingCriteriaInputSteps: TypeAlias = list[
    "capo_connect.types.routing_criteria_input_step.RoutingCriteriaInputStep"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingCriteriaInputSteps) -> list:
    import capo_connect.types.routing_criteria_input_step

    out: list = []
    for item in value:
        out.append(capo_connect.types.routing_criteria_input_step._serialize_json(item))
    return out
