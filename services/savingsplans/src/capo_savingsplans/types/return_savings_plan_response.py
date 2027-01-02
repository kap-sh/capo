"""Generated from Smithy shape ``com.amazonaws.savingsplans#ReturnSavingsPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_id


class ReturnSavingsPlanResponse(TypedDict, closed=True):
    savings_plan_id: NotRequired[
        "capo_savingsplans.types.savings_plan_id.SavingsPlanId"
    ]
    """<p>The ID of the Savings Plan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReturnSavingsPlanResponse:
    out: ReturnSavingsPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("savingsPlanId") is not None:
        out["savings_plan_id"] = data["savingsPlanId"]
    return out
