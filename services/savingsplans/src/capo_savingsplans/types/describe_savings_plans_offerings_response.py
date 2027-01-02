"""Generated from Smithy shape ``com.amazonaws.savingsplans#DescribeSavingsPlansOfferingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.pagination_token
    import capo_savingsplans.types.savings_plan_offerings_list


class DescribeSavingsPlansOfferingsResponse(TypedDict, closed=True):
    search_results: NotRequired[
        "capo_savingsplans.types.savings_plan_offerings_list.SavingsPlanOfferingsList"
    ]
    """<p>Information about the Savings Plans offerings.</p>"""
    next_token: NotRequired["capo_savingsplans.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSavingsPlansOfferingsResponse:
    out: DescribeSavingsPlansOfferingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("searchResults") is not None:
        import capo_savingsplans.types.savings_plan_offerings_list

        out["search_results"] = (
            capo_savingsplans.types.savings_plan_offerings_list._deserialize_json(
                data["searchResults"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
