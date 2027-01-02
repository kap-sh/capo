"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetActionsForAccountResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.actions
    import capo_budgets.types.generic_string


class DescribeBudgetActionsForAccountResponse(TypedDict, closed=True):
    actions: "capo_budgets.types.actions.Actions"
    """<p> A list of the budget action resources information. </p>"""
    next_token: NotRequired["capo_budgets.types.generic_string.GenericString"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeBudgetActionsForAccountResponse:
    out: DescribeBudgetActionsForAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("Actions") is not None:
        import capo_budgets.types.actions

        out["actions"] = capo_budgets.types.actions._deserialize_aws_json_1_1(
            data["Actions"]
        )
    else:
        out["actions"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: DescribeBudgetActionsForAccountResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "actions" in value:
        import capo_budgets.types.actions

        out["actions"] = capo_budgets.types.actions._redact_sensitive(value["actions"])
    return out
