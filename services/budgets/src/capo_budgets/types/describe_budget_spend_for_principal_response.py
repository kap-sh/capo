"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetSpendForPrincipalResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.per_budget_spend_item_list
    import capo_budgets.types.spend_pagination_token


class DescribeBudgetSpendForPrincipalResponse(TypedDict, closed=True):
    spend_by_budget: (
        "capo_budgets.types.per_budget_spend_item_list.PerBudgetSpendItemList"
    )
    """<p>The principal's spend in each budget. Each item has the budget's own current period.</p>"""
    next_token: NotRequired[
        "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
    ]
    """<p>The pagination token in the service response that indicates the next set of results that you can retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeBudgetSpendForPrincipalResponse) -> dict:
    out: dict = {}
    import capo_budgets.types.per_budget_spend_item_list

    out["SpendByBudget"] = (
        capo_budgets.types.per_budget_spend_item_list.serialize_aws_json_1_1(
            value["spend_by_budget"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeBudgetSpendForPrincipalResponse:
    out: DescribeBudgetSpendForPrincipalResponse = {}  # type: ignore[typeddict-item]
    if data.get("SpendByBudget") is not None:
        import capo_budgets.types.per_budget_spend_item_list

        out["spend_by_budget"] = (
            capo_budgets.types.per_budget_spend_item_list.deserialize_aws_json_1_1(
                data["SpendByBudget"]
            )
        )
    else:
        out["spend_by_budget"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: DescribeBudgetSpendForPrincipalResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "spend_by_budget" in value:
        import capo_budgets.types.per_budget_spend_item_list

        out["spend_by_budget"] = (
            capo_budgets.types.per_budget_spend_item_list.redact_sensitive(
                value["spend_by_budget"]
            )
        )
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
