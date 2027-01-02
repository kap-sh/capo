"""Generated from Smithy shape ``com.amazonaws.braket#SearchSpendingLimitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.spending_limit_summary_list


class SearchSpendingLimitsResponse(TypedDict, closed=True):
    spending_limits: (
        "capo_braket.types.spending_limit_summary_list.SpendingLimitSummaryList"
    )
    """<p>An array of spending limit summaries that match the specified filters.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchSpendingLimitsResponse:
    out: SearchSpendingLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("spendingLimits") is not None:
        import capo_braket.types.spending_limit_summary_list

        out["spending_limits"] = (
            capo_braket.types.spending_limit_summary_list._deserialize_json(
                data["spendingLimits"]
            )
        )
    else:
        out["spending_limits"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
