"""Generated from Smithy shape ``com.amazonaws.budgets#ExecuteBudgetActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.action_id
    import capo_budgets.types.budget_name
    import capo_budgets.types.execution_type


class ExecuteBudgetActionRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    action_id: "capo_budgets.types.action_id.ActionId"
    """<p> A system-generated universally unique identifier (UUID) for the action. </p>"""
    execution_type: "capo_budgets.types.execution_type.ExecutionType"
    """<p> The type of execution. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecuteBudgetActionRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    out["BudgetName"] = value["budget_name"]
    out["ActionId"] = value["action_id"]
    import capo_budgets.types.execution_type

    out["ExecutionType"] = capo_budgets.types.execution_type._serialize_aws_json_1_1(
        value["execution_type"]
    )
    return out
