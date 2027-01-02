"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceImprovementPlan``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_id
    import capo_wellarchitected.types.display_text
    import capo_wellarchitected.types.improvement_plan_url


class ChoiceImprovementPlan(TypedDict, closed=True):
    choice_id: NotRequired["capo_wellarchitected.types.choice_id.ChoiceId"]
    display_text: NotRequired["capo_wellarchitected.types.display_text.DisplayText"]
    """<p>The display text for the improvement plan.</p>"""
    improvement_plan_url: NotRequired[
        "capo_wellarchitected.types.improvement_plan_url.ImprovementPlanUrl"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChoiceImprovementPlan:
    out: ChoiceImprovementPlan = {}  # type: ignore[typeddict-item]
    if data.get("ChoiceId") is not None:
        out["choice_id"] = data["ChoiceId"]
    if data.get("DisplayText") is not None:
        out["display_text"] = data["DisplayText"]
    if data.get("ImprovementPlanUrl") is not None:
        out["improvement_plan_url"] = data["ImprovementPlanUrl"]
    return out
