"""Generated from Smithy shape ``com.amazonaws.savingsplans#DescribeSavingsPlansRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.max_results
    import capo_savingsplans.types.pagination_token
    import capo_savingsplans.types.savings_plan_arn_list
    import capo_savingsplans.types.savings_plan_filter_list
    import capo_savingsplans.types.savings_plan_id_list
    import capo_savingsplans.types.savings_plan_state_list


class DescribeSavingsPlansRequest(TypedDict, closed=True):
    savings_plan_arns: NotRequired[
        "capo_savingsplans.types.savings_plan_arn_list.SavingsPlanArnList"
    ]
    """<p>The Amazon Resource Names (ARN) of the Savings Plans.</p>"""
    savings_plan_ids: NotRequired[
        "capo_savingsplans.types.savings_plan_id_list.SavingsPlanIdList"
    ]
    """<p>The IDs of the Savings Plans.</p>"""
    next_token: NotRequired["capo_savingsplans.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results.</p>"""
    max_results: NotRequired["capo_savingsplans.types.max_results.MaxResults"]
    """<p>The maximum number of results to return with a single call. To retrieve additional results, make another call with the returned token value.</p>"""
    states: NotRequired[
        "capo_savingsplans.types.savings_plan_state_list.SavingsPlanStateList"
    ]
    """<p>The current states of the Savings Plans.</p>"""
    filters: NotRequired[
        "capo_savingsplans.types.savings_plan_filter_list.SavingsPlanFilterList"
    ]
    """<p>The filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSavingsPlansRequest) -> dict:
    out: dict = {}
    if "savings_plan_arns" in value:
        import capo_savingsplans.types.savings_plan_arn_list

        out["savingsPlanArns"] = (
            capo_savingsplans.types.savings_plan_arn_list._serialize_json(
                value["savings_plan_arns"]
            )
        )
    if "savings_plan_ids" in value:
        import capo_savingsplans.types.savings_plan_id_list

        out["savingsPlanIds"] = (
            capo_savingsplans.types.savings_plan_id_list._serialize_json(
                value["savings_plan_ids"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "states" in value:
        import capo_savingsplans.types.savings_plan_state_list

        out["states"] = capo_savingsplans.types.savings_plan_state_list._serialize_json(
            value["states"]
        )
    if "filters" in value:
        import capo_savingsplans.types.savings_plan_filter_list

        out["filters"] = (
            capo_savingsplans.types.savings_plan_filter_list._serialize_json(
                value["filters"]
            )
        )
    return out
