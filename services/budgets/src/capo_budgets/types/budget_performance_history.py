"""Generated from Smithy shape ``com.amazonaws.budgets#BudgetPerformanceHistory``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.billing_view_arn
    import capo_budgets.types.budget_name
    import capo_budgets.types.budget_type
    import capo_budgets.types.budgeted_and_actual_amounts_list
    import capo_budgets.types.cost_filters
    import capo_budgets.types.cost_types
    import capo_budgets.types.expression
    import capo_budgets.types.metrics
    import capo_budgets.types.time_unit


class BudgetPerformanceHistory(TypedDict, closed=True):
    budget_name: NotRequired["capo_budgets.types.budget_name.BudgetName"]
    budget_type: NotRequired["capo_budgets.types.budget_type.BudgetType"]
    cost_filters: NotRequired["capo_budgets.types.cost_filters.CostFilters"]
    """<p>The history of the cost filters for a budget during the specified time period.</p>"""
    cost_types: NotRequired["capo_budgets.types.cost_types.CostTypes"]
    """<p>The history of the cost types for a budget during the specified time period.</p>"""
    time_unit: NotRequired["capo_budgets.types.time_unit.TimeUnit"]
    billing_view_arn: NotRequired["capo_budgets.types.billing_view_arn.BillingViewArn"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>"""
    budgeted_and_actual_amounts_list: NotRequired[
        "capo_budgets.types.budgeted_and_actual_amounts_list.BudgetedAndActualAmountsList"
    ]
    """<p>A list of amounts of cost or usage that you created budgets for, which are compared to your actual costs or usage.</p>"""
    filter_expression: NotRequired["capo_budgets.types.expression.Expression"]
    """<p>The filtering dimensions for the budget and their corresponding values.</p>"""
    metrics: NotRequired["capo_budgets.types.metrics.Metrics"]
    """<p>The definition for how the budget data is aggregated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BudgetPerformanceHistory:
    out: BudgetPerformanceHistory = {}  # type: ignore[typeddict-item]
    if data.get("BudgetName") is not None:
        out["budget_name"] = data["BudgetName"]
    if data.get("BudgetType") is not None:
        import capo_budgets.types.budget_type

        out["budget_type"] = capo_budgets.types.budget_type._deserialize_aws_json_1_1(
            data["BudgetType"]
        )
    if data.get("CostFilters") is not None:
        import capo_budgets.types.cost_filters

        out["cost_filters"] = capo_budgets.types.cost_filters._deserialize_aws_json_1_1(
            data["CostFilters"]
        )
    if data.get("CostTypes") is not None:
        import capo_budgets.types.cost_types

        out["cost_types"] = capo_budgets.types.cost_types._deserialize_aws_json_1_1(
            data["CostTypes"]
        )
    if data.get("TimeUnit") is not None:
        import capo_budgets.types.time_unit

        out["time_unit"] = capo_budgets.types.time_unit._deserialize_aws_json_1_1(
            data["TimeUnit"]
        )
    if data.get("BillingViewArn") is not None:
        out["billing_view_arn"] = data["BillingViewArn"]
    if data.get("BudgetedAndActualAmountsList") is not None:
        import capo_budgets.types.budgeted_and_actual_amounts_list

        out["budgeted_and_actual_amounts_list"] = (
            capo_budgets.types.budgeted_and_actual_amounts_list._deserialize_aws_json_1_1(
                data["BudgetedAndActualAmountsList"]
            )
        )
    if data.get("FilterExpression") is not None:
        import capo_budgets.types.expression

        out["filter_expression"] = (
            capo_budgets.types.expression._deserialize_aws_json_1_1(
                data["FilterExpression"]
            )
        )
    if data.get("Metrics") is not None:
        import capo_budgets.types.metrics

        out["metrics"] = capo_budgets.types.metrics._deserialize_aws_json_1_1(
            data["Metrics"]
        )
    return out


def _redact_sensitive(value: BudgetPerformanceHistory) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filter_expression" in value:
        import capo_budgets.types.expression

        out["filter_expression"] = capo_budgets.types.expression._redact_sensitive(
            value["filter_expression"]
        )
    return out
