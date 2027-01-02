"""Generated from Smithy shape ``com.amazonaws.budgets#UpdateBudgetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.budget


class UpdateBudgetRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budget that you want to update.</p>"""
    new_budget: "capo_budgets.types.budget.Budget"
    """<p>The budget that you want to update your budget to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateBudgetRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    import capo_budgets.types.budget

    out["NewBudget"] = capo_budgets.types.budget._serialize_aws_json_1_1(
        value["new_budget"]
    )
    return out


def _redact_sensitive(value: UpdateBudgetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "new_budget" in value:
        import capo_budgets.types.budget

        out["new_budget"] = capo_budgets.types.budget._redact_sensitive(
            value["new_budget"]
        )
    return out
