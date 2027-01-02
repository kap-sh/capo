"""Generated from Smithy shape ``com.amazonaws.savingsplans#DescribeSavingsPlanRatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.pagination_token
    import capo_savingsplans.types.savings_plan_id
    import capo_savingsplans.types.savings_plan_rate_list


class DescribeSavingsPlanRatesResponse(TypedDict, closed=True):
    savings_plan_id: NotRequired[
        "capo_savingsplans.types.savings_plan_id.SavingsPlanId"
    ]
    """<p>The ID of the Savings Plan.</p>"""
    search_results: NotRequired[
        "capo_savingsplans.types.savings_plan_rate_list.SavingsPlanRateList"
    ]
    """<p>Information about the Savings Plan rates.</p>"""
    next_token: NotRequired["capo_savingsplans.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSavingsPlanRatesResponse:
    out: DescribeSavingsPlanRatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("savingsPlanId") is not None:
        out["savings_plan_id"] = data["savingsPlanId"]
    if data.get("searchResults") is not None:
        import capo_savingsplans.types.savings_plan_rate_list

        out["search_results"] = (
            capo_savingsplans.types.savings_plan_rate_list._deserialize_json(
                data["searchResults"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
