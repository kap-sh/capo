"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetSpendRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.budget_name
    import capo_budgets.types.expression
    import capo_budgets.types.group_definitions
    import capo_budgets.types.max_results_describe_budgets
    import capo_budgets.types.spend_pagination_token


class DescribeBudgetSpendRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budget.</p>"""
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    """<p>The name of the budget whose spend you want to describe.</p>"""
    group_by: NotRequired["capo_budgets.types.group_definitions.GroupDefinitions"]
    """<p>How to group the spend. You can specify no entry or one entry. To get one row for each principal, specify one <code>DIMENSION</code> entry whose key is the budget's <code>SpendAttributions</code> value. If you don't specify <code>GroupBy</code>, the response uses the budget's <code>BudgetLimitDimensions</code>.</p>"""
    filter_expression: NotRequired["capo_budgets.types.expression.Expression"]
    """<p>The principals to return spend for. Specify one <code>Dimensions</code> clause whose key is the budget's <code>SpendAttributions</code> value, with the <code>EQUALS</code> match option and 1 to 20 principal IDs. If you don't specify <code>FilterExpression</code>, Amazon Web Services Budgets returns spend for every principal that has spend in the budget.</p>"""
    max_results: NotRequired[
        "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
    ]
    """<p>The maximum number of results to return in one page. Valid range is 1 to 1000. If you don't specify <code>MaxResults</code>, the default is 100.</p>"""
    next_token: NotRequired[
        "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
    ]
    """<p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeBudgetSpendRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    out["BudgetName"] = value["budget_name"]
    if "group_by" in value:
        import capo_budgets.types.group_definitions

        out["GroupBy"] = capo_budgets.types.group_definitions.serialize_aws_json_1_1(
            value["group_by"]
        )
    if "filter_expression" in value:
        import capo_budgets.types.expression

        out["FilterExpression"] = capo_budgets.types.expression.serialize_aws_json_1_1(
            value["filter_expression"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeBudgetSpendRequest:
    out: DescribeBudgetSpendRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("BudgetName") is not None:
        out["budget_name"] = data["BudgetName"]
    else:
        out["budget_name"] = ""
    if data.get("GroupBy") is not None:
        import capo_budgets.types.group_definitions

        out["group_by"] = capo_budgets.types.group_definitions.deserialize_aws_json_1_1(
            data["GroupBy"]
        )
    if data.get("FilterExpression") is not None:
        import capo_budgets.types.expression

        out["filter_expression"] = (
            capo_budgets.types.expression.deserialize_aws_json_1_1(
                data["FilterExpression"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: DescribeBudgetSpendRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filter_expression" in value:
        import capo_budgets.types.expression

        out["filter_expression"] = capo_budgets.types.expression.redact_sensitive(
            value["filter_expression"]
        )
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
