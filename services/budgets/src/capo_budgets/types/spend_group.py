"""Generated from Smithy shape ``com.amazonaws.budgets#SpendGroup``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.generic_timestamp
    import capo_budgets.types.limit_status
    import capo_budgets.types.spend
    import capo_budgets.types.spend_group_keys


class SpendGroup(TypedDict, closed=True):
    keys: NotRequired["capo_budgets.types.spend_group_keys.SpendGroupKeys"]
    """<p>The values that identify the row, one for each entry in <code>GroupDefinitions</code>, in the same order. When you group by the budget's <code>SpendAttributions</code> key, the value is the ID of the principal. The list is empty for the total spend of a budget without <code>BudgetLimitDimensions</code>.</p>"""
    spend: NotRequired["capo_budgets.types.spend.Spend"]
    """<p>The spend of the row in the current period.</p>"""
    limit_status: NotRequired["capo_budgets.types.limit_status.LimitStatus"]
    """<p>Specifies whether the spend has reached the budget limit that the row counts toward. That limit is the principal's own limit, or the limit of the whole budget.</p>"""
    last_usage_time: NotRequired[
        "capo_budgets.types.generic_timestamp.GenericTimestamp"
    ]
    """<p>The time of the most recent usage that counts toward the row. Amazon Web Services Budgets doesn't return this field when the budget has no <code>BudgetLimitDimensions</code> or when the budget has no usage in the current period yet.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SpendGroup) -> dict:
    out: dict = {}
    if "keys" in value:
        import capo_budgets.types.spend_group_keys

        out["Keys"] = capo_budgets.types.spend_group_keys.serialize_aws_json_1_1(
            value["keys"]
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
    return out


def deserialize_aws_json_1_1(data: dict) -> SpendGroup:
    out: SpendGroup = {}  # type: ignore[typeddict-item]
    if data.get("Keys") is not None:
        import capo_budgets.types.spend_group_keys

        out["keys"] = capo_budgets.types.spend_group_keys.deserialize_aws_json_1_1(
            data["Keys"]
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
    return out


def redact_sensitive(value: SpendGroup) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "keys" in value:
        out["keys"] = "*** Sensitive Data Redacted ***"
    return out
