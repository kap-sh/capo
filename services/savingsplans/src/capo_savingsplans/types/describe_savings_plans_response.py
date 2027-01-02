"""Generated from Smithy shape ``com.amazonaws.savingsplans#DescribeSavingsPlansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.pagination_token
    import capo_savingsplans.types.savings_plan_list


class DescribeSavingsPlansResponse(TypedDict, closed=True):
    savings_plans: NotRequired[
        "capo_savingsplans.types.savings_plan_list.SavingsPlanList"
    ]
    """<p>Information about the Savings Plans.</p>"""
    next_token: NotRequired["capo_savingsplans.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSavingsPlansResponse:
    out: DescribeSavingsPlansResponse = {}  # type: ignore[typeddict-item]
    if data.get("savingsPlans") is not None:
        import capo_savingsplans.types.savings_plan_list

        out["savings_plans"] = (
            capo_savingsplans.types.savings_plan_list._deserialize_json(
                data["savingsPlans"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
