"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceImprovementPlans``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_improvement_plan

ChoiceImprovementPlans: TypeAlias = list[
    "capo_wellarchitected.types.choice_improvement_plan.ChoiceImprovementPlan"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChoiceImprovementPlans:
    import capo_wellarchitected.types.choice_improvement_plan

    out: ChoiceImprovementPlans = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.choice_improvement_plan._deserialize_json(item)
        )
    return out
