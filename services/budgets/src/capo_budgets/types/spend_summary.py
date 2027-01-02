"""Generated from Smithy shape ``com.amazonaws.budgets#SpendSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.generic_timestamp
    import capo_budgets.types.spend
    import capo_budgets.types.spend_principal_count


class SpendSummary(TypedDict, closed=True):
    principals_with_spend: NotRequired[
        "capo_budgets.types.spend_principal_count.SpendPrincipalCount"
    ]
    """<p>The number of principals that have spend in the current period. Amazon Web Services Budgets doesn't return this field for a budget without <code>BudgetLimitDimensions</code>.</p>"""
    limits_reached: NotRequired[
        "capo_budgets.types.spend_principal_count.SpendPrincipalCount"
    ]
    """<p>The number of budget limits that have been reached in the current period. Amazon Web Services Budgets doesn't return this field for a budget that has no <code>BudgetLimitDimensions</code>.</p>"""
    total_spend: NotRequired["capo_budgets.types.spend.Spend"]
    """<p>The total spend of the budget in the current period.</p>"""
    last_updated_time: NotRequired[
        "capo_budgets.types.generic_timestamp.GenericTimestamp"
    ]
    """<p>The time when Amazon Web Services Budgets last updated the spend for the current period.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpendSummary) -> dict:
    out: dict = {}
    if "principals_with_spend" in value:
        out["PrincipalsWithSpend"] = value["principals_with_spend"]
    if "limits_reached" in value:
        out["LimitsReached"] = value["limits_reached"]
    if "total_spend" in value:
        import capo_budgets.types.spend

        out["TotalSpend"] = capo_budgets.types.spend._serialize_aws_json_1_1(
            value["total_spend"]
        )
    if "last_updated_time" in value:
        import capo_budgets.types.generic_timestamp

        out["LastUpdatedTime"] = (
            capo_budgets.types.generic_timestamp._serialize_aws_json_1_1(
                value["last_updated_time"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SpendSummary:
    out: SpendSummary = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalsWithSpend") is not None:
        out["principals_with_spend"] = data["PrincipalsWithSpend"]
    if data.get("LimitsReached") is not None:
        out["limits_reached"] = data["LimitsReached"]
    if data.get("TotalSpend") is not None:
        import capo_budgets.types.spend

        out["total_spend"] = capo_budgets.types.spend._deserialize_aws_json_1_1(
            data["TotalSpend"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_budgets.types.generic_timestamp

        out["last_updated_time"] = (
            capo_budgets.types.generic_timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    return out
