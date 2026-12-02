"""Generated from Smithy shape ``com.amazonaws.budgets#PerBudgetSpendItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.budget_limit_dimensions
    import capo_budgets.types.budget_name
    import capo_budgets.types.generic_timestamp
    import capo_budgets.types.limit_status
    import capo_budgets.types.spend
    import capo_budgets.types.spend_group_keys
    import capo_budgets.types.time_period


class PerBudgetSpendItem(TypedDict, closed=True):
    budget_name: NotRequired["capo_budgets.types.budget_name.BudgetName"]
    """<p>The name of the budget.</p>"""
    budget_limit: NotRequired["capo_budgets.types.spend.Spend"]
    """<p>The budget limit that applies to the principal.</p>"""
    time_period: NotRequired["capo_budgets.types.time_period.TimePeriod"]
    """<p>The current period of the budget.</p>"""
    spend: NotRequired["capo_budgets.types.spend.Spend"]
    """<p>The principal's spend in the budget for the current period.</p>"""
    limit_status: NotRequired["capo_budgets.types.limit_status.LimitStatus"]
    """<p>Specifies whether the principal's spend has reached the budget limit.</p>"""
    last_usage_time: NotRequired[
        "capo_budgets.types.generic_timestamp.GenericTimestamp"
    ]
    """<p>The time of the principal's most recent usage that counts toward the budget.</p>"""
    budget_limit_dimensions: NotRequired[
        "capo_budgets.types.budget_limit_dimensions.BudgetLimitDimensions"
    ]
    """<p>The dimension that the budget limit applies to.</p>"""
    last_updated_time: NotRequired[
        "capo_budgets.types.generic_timestamp.GenericTimestamp"
    ]
    """<p>The time when Amazon Web Services Budgets last updated the spend for the current period.</p>"""
    keys: NotRequired["capo_budgets.types.spend_group_keys.SpendGroupKeys"]
    """<p>The values of the budget's <code>BudgetLimitDimensions</code>, in the same order. For a budget with a limit for each principal, this is the ID of the principal. For a budget with one limit for all principals, the list is empty.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PerBudgetSpendItem) -> dict:
    out: dict = {}
    if "budget_name" in value:
        out["BudgetName"] = value["budget_name"]
    if "budget_limit" in value:
        import capo_budgets.types.spend

        out["BudgetLimit"] = capo_budgets.types.spend.serialize_aws_json_1_1(
            value["budget_limit"]
        )
    if "time_period" in value:
        import capo_budgets.types.time_period

        out["TimePeriod"] = capo_budgets.types.time_period.serialize_aws_json_1_1(
            value["time_period"]
        )
    if "spend" in value:
        import capo_budgets.types.spend

        out["Spend"] = capo_budgets.types.spend.serialize_aws_json_1_1(value["spend"])
    if "limit_status" in value:
        import capo_budgets.types.limit_status

        out["LimitStatus"] = capo_budgets.types.limit_status.serialize_aws_json_1_1(
            value["limit_status"]
        )
    if "last_usage_time" in value:
        import capo_budgets.types.generic_timestamp

        out["LastUsageTime"] = (
            capo_budgets.types.generic_timestamp.serialize_aws_json_1_1(
                value["last_usage_time"]
            )
        )
    if "budget_limit_dimensions" in value:
        import capo_budgets.types.budget_limit_dimensions

        out["BudgetLimitDimensions"] = (
            capo_budgets.types.budget_limit_dimensions.serialize_aws_json_1_1(
                value["budget_limit_dimensions"]
            )
        )
    if "last_updated_time" in value:
        import capo_budgets.types.generic_timestamp

        out["LastUpdatedTime"] = (
            capo_budgets.types.generic_timestamp.serialize_aws_json_1_1(
                value["last_updated_time"]
            )
        )
    if "keys" in value:
        import capo_budgets.types.spend_group_keys

        out["Keys"] = capo_budgets.types.spend_group_keys.serialize_aws_json_1_1(
            value["keys"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PerBudgetSpendItem:
    out: PerBudgetSpendItem = {}  # type: ignore[typeddict-item]
    if data.get("BudgetName") is not None:
        out["budget_name"] = data["BudgetName"]
    if data.get("BudgetLimit") is not None:
        import capo_budgets.types.spend

        out["budget_limit"] = capo_budgets.types.spend.deserialize_aws_json_1_1(
            data["BudgetLimit"]
        )
    if data.get("TimePeriod") is not None:
        import capo_budgets.types.time_period

        out["time_period"] = capo_budgets.types.time_period.deserialize_aws_json_1_1(
            data["TimePeriod"]
        )
    if data.get("Spend") is not None:
        import capo_budgets.types.spend

        out["spend"] = capo_budgets.types.spend.deserialize_aws_json_1_1(data["Spend"])
    if data.get("LimitStatus") is not None:
        import capo_budgets.types.limit_status

        out["limit_status"] = capo_budgets.types.limit_status.deserialize_aws_json_1_1(
            data["LimitStatus"]
        )
    if data.get("LastUsageTime") is not None:
        import capo_budgets.types.generic_timestamp

        out["last_usage_time"] = (
            capo_budgets.types.generic_timestamp.deserialize_aws_json_1_1(
                data["LastUsageTime"]
            )
        )
    if data.get("BudgetLimitDimensions") is not None:
        import capo_budgets.types.budget_limit_dimensions

        out["budget_limit_dimensions"] = (
            capo_budgets.types.budget_limit_dimensions.deserialize_aws_json_1_1(
                data["BudgetLimitDimensions"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_budgets.types.generic_timestamp

        out["last_updated_time"] = (
            capo_budgets.types.generic_timestamp.deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("Keys") is not None:
        import capo_budgets.types.spend_group_keys

        out["keys"] = capo_budgets.types.spend_group_keys.deserialize_aws_json_1_1(
            data["Keys"]
        )
    return out


def redact_sensitive(value: PerBudgetSpendItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "keys" in value:
        out["keys"] = "*** Sensitive Data Redacted ***"
    return out
