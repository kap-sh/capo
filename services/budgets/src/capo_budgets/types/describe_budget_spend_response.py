"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetSpendResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.budget_limit_dimensions
    import capo_budgets.types.generic_timestamp
    import capo_budgets.types.group_definitions
    import capo_budgets.types.spend
    import capo_budgets.types.spend_group_list
    import capo_budgets.types.spend_pagination_token
    import capo_budgets.types.time_period


class DescribeBudgetSpendResponse(TypedDict, closed=True):
    budget_limit: NotRequired["capo_budgets.types.spend.Spend"]
    """<p>The budget limit of the budget.</p>"""
    budget_limit_dimensions: NotRequired[
        "capo_budgets.types.budget_limit_dimensions.BudgetLimitDimensions"
    ]
    """<p>The dimension that the budget limit applies to. With this value and <code>BudgetLimit</code>, you can tell whether a row is a principal's own limit or a share of a limit for all principals.</p>"""
    group_definitions: NotRequired[
        "capo_budgets.types.group_definitions.GroupDefinitions"
    ]
    """<p>The grouping that the response uses. The <code>Keys</code> of each row in <code>SpendByGroup</code> follow this order.</p>"""
    spend_by_group: NotRequired["capo_budgets.types.spend_group_list.SpendGroupList"]
    """<p>The rows of spend for the current period.</p>"""
    time_period: NotRequired["capo_budgets.types.time_period.TimePeriod"]
    """<p>The current period of the budget.</p>"""
    last_updated_time: NotRequired[
        "capo_budgets.types.generic_timestamp.GenericTimestamp"
    ]
    """<p>The time when Amazon Web Services Budgets last updated the spend for the current period.</p>"""
    next_token: NotRequired[
        "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
    ]
    """<p>The pagination token in the service response that indicates the next set of results that you can retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeBudgetSpendResponse) -> dict:
    out: dict = {}
    if "budget_limit" in value:
        import capo_budgets.types.spend

        out["BudgetLimit"] = capo_budgets.types.spend.serialize_aws_json_1_1(
            value["budget_limit"]
        )
    if "budget_limit_dimensions" in value:
        import capo_budgets.types.budget_limit_dimensions

        out["BudgetLimitDimensions"] = (
            capo_budgets.types.budget_limit_dimensions.serialize_aws_json_1_1(
                value["budget_limit_dimensions"]
            )
        )
    if "group_definitions" in value:
        import capo_budgets.types.group_definitions

        out["GroupDefinitions"] = (
            capo_budgets.types.group_definitions.serialize_aws_json_1_1(
                value["group_definitions"]
            )
        )
    if "spend_by_group" in value:
        import capo_budgets.types.spend_group_list

        out["SpendByGroup"] = (
            capo_budgets.types.spend_group_list.serialize_aws_json_1_1(
                value["spend_by_group"]
            )
        )
    if "time_period" in value:
        import capo_budgets.types.time_period

        out["TimePeriod"] = capo_budgets.types.time_period.serialize_aws_json_1_1(
            value["time_period"]
        )
    if "last_updated_time" in value:
        import capo_budgets.types.generic_timestamp

        out["LastUpdatedTime"] = (
            capo_budgets.types.generic_timestamp.serialize_aws_json_1_1(
                value["last_updated_time"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeBudgetSpendResponse:
    out: DescribeBudgetSpendResponse = {}  # type: ignore[typeddict-item]
    if data.get("BudgetLimit") is not None:
        import capo_budgets.types.spend

        out["budget_limit"] = capo_budgets.types.spend.deserialize_aws_json_1_1(
            data["BudgetLimit"]
        )
    if data.get("BudgetLimitDimensions") is not None:
        import capo_budgets.types.budget_limit_dimensions

        out["budget_limit_dimensions"] = (
            capo_budgets.types.budget_limit_dimensions.deserialize_aws_json_1_1(
                data["BudgetLimitDimensions"]
            )
        )
    if data.get("GroupDefinitions") is not None:
        import capo_budgets.types.group_definitions

        out["group_definitions"] = (
            capo_budgets.types.group_definitions.deserialize_aws_json_1_1(
                data["GroupDefinitions"]
            )
        )
    if data.get("SpendByGroup") is not None:
        import capo_budgets.types.spend_group_list

        out["spend_by_group"] = (
            capo_budgets.types.spend_group_list.deserialize_aws_json_1_1(
                data["SpendByGroup"]
            )
        )
    if data.get("TimePeriod") is not None:
        import capo_budgets.types.time_period

        out["time_period"] = capo_budgets.types.time_period.deserialize_aws_json_1_1(
            data["TimePeriod"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_budgets.types.generic_timestamp

        out["last_updated_time"] = (
            capo_budgets.types.generic_timestamp.deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: DescribeBudgetSpendResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "spend_by_group" in value:
        import capo_budgets.types.spend_group_list

        out["spend_by_group"] = capo_budgets.types.spend_group_list.redact_sensitive(
            value["spend_by_group"]
        )
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
