"""Generated from Smithy shape ``com.amazonaws.budgets#HealthStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.generic_timestamp
    import capo_budgets.types.health_status_reason
    import capo_budgets.types.health_status_value


class HealthStatus(TypedDict, closed=True):
    status: NotRequired["capo_budgets.types.health_status_value.HealthStatusValue"]
    """<p>The current status of the billing view resource.</p>"""
    status_reason: NotRequired[
        "capo_budgets.types.health_status_reason.HealthStatusReason"
    ]
    """<p>The reason for the current status.</p> <ul> <li> <p> <code>BILLING_VIEW_NO_ACCESS</code>: The billing view resource does not grant <code>billing:GetBillingViewData</code> permission to this account.</p> </li> <li> <p> <code>BILLING_VIEW_UNHEALTHY</code>: The billing view associated with the budget is unhealthy.</p> </li> <li> <p> <code>FILTER_INVALID</code>: The filter contains reference to an account you do not have access to.</p> </li> <li> <p> <code>MULTI_YEAR_HISTORICAL_DATA_DISABLED</code>: The budget is not being updated. Enable multi-year historical data in your Cost Management preferences.</p> </li> <li> <p> <code>IDENTITY_CENTER_PREFERENCE_CHANGED</code>: The IAM Identity Center instance that the budget uses no longer matches the instance in your account's Cost Management preferences.</p> </li> </ul>"""
    last_updated_time: NotRequired[
        "capo_budgets.types.generic_timestamp.GenericTimestamp"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HealthStatus) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_budgets.types.health_status_value

        out["Status"] = capo_budgets.types.health_status_value._serialize_aws_json_1_1(
            value["status"]
        )
    if "status_reason" in value:
        import capo_budgets.types.health_status_reason

        out["StatusReason"] = (
            capo_budgets.types.health_status_reason._serialize_aws_json_1_1(
                value["status_reason"]
            )
        )
    if "last_updated_time" in value:
        import capo_budgets.types.generic_timestamp

        out["LastUpdatedTime"] = (
            capo_budgets.types.generic_timestamp._serialize_aws_json_1_1(
                value["last_updated_time"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HealthStatus:
    out: HealthStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_budgets.types.health_status_value

        out["status"] = (
            capo_budgets.types.health_status_value._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        import capo_budgets.types.health_status_reason

        out["status_reason"] = (
            capo_budgets.types.health_status_reason._deserialize_aws_json_1_1(
                data["StatusReason"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_budgets.types.generic_timestamp

        out["last_updated_time"] = (
            capo_budgets.types.generic_timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    return out
