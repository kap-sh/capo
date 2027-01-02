"""Generated from Smithy shape ``com.amazonaws.savingsplans#DescribeSavingsPlansOfferingRatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.pagination_token
    import capo_savingsplans.types.savings_plan_offering_rates_list


class DescribeSavingsPlansOfferingRatesResponse(TypedDict, closed=True):
    search_results: NotRequired[
        "capo_savingsplans.types.savings_plan_offering_rates_list.SavingsPlanOfferingRatesList"
    ]
    """<p>Information about the Savings Plans offering rates.</p>"""
    next_token: NotRequired["capo_savingsplans.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSavingsPlansOfferingRatesResponse:
    out: DescribeSavingsPlansOfferingRatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("searchResults") is not None:
        import capo_savingsplans.types.savings_plan_offering_rates_list

        out["search_results"] = (
            capo_savingsplans.types.savings_plan_offering_rates_list._deserialize_json(
                data["searchResults"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
