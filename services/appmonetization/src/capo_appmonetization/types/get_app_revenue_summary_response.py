"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppRevenueSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.billing_period
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.currency
    import capo_appmonetization.types.revenue_group_list
    import capo_appmonetization.types.revenue_summary_dimension
    import capo_appmonetization.types.timestamp


class GetAppRevenueSummaryResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    period: "capo_appmonetization.types.billing_period.BillingPeriod"
    """The billing period, in "YYYY-MM" form, that the summary covers."""
    currency: "capo_appmonetization.types.currency.Currency"
    """The ISO 4217 currency code of the revenue amounts."""
    group_by: (
        "capo_appmonetization.types.revenue_summary_dimension.RevenueSummaryDimension"
    )
    """The dimension that the summary is grouped by."""
    total_revenue: "capo_appmonetization.types.cost_value.CostValue"
    """The total revenue for the period, as the sum of subscription and usage revenue."""
    subscription_revenue: "capo_appmonetization.types.cost_value.CostValue"
    """The subscription revenue for the period."""
    usage_revenue: "capo_appmonetization.types.cost_value.CostValue"
    """The usage-based revenue for the period."""
    groups: "capo_appmonetization.types.revenue_group_list.RevenueGroupList"
    """One row per value of the groupBy dimension (revenue per plan)."""
    updated_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the summary was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppRevenueSummaryResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["period"] = value["period"]
    import capo_appmonetization.types.currency

    out["currency"] = capo_appmonetization.types.currency.serialize_json(
        value["currency"]
    )
    import capo_appmonetization.types.revenue_summary_dimension

    out["groupBy"] = (
        capo_appmonetization.types.revenue_summary_dimension.serialize_json(
            value["group_by"]
        )
    )
    out["totalRevenue"] = value["total_revenue"]
    out["subscriptionRevenue"] = value["subscription_revenue"]
    out["usageRevenue"] = value["usage_revenue"]
    import capo_appmonetization.types.revenue_group_list

    out["groups"] = capo_appmonetization.types.revenue_group_list.serialize_json(
        value["groups"]
    )
    import capo_appmonetization.types.timestamp

    out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetAppRevenueSummaryResponse:
    out: GetAppRevenueSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("period") is not None:
        out["period"] = data["period"]
    else:
        out["period"] = ""
    if data.get("currency") is not None:
        import capo_appmonetization.types.currency

        out["currency"] = capo_appmonetization.types.currency.deserialize_json(
            data["currency"]
        )
    else:
        import typing

        out["currency"] = typing.cast(
            "capo_appmonetization.types.currency.Currency", ""
        )
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.revenue_summary_dimension

        out["group_by"] = (
            capo_appmonetization.types.revenue_summary_dimension.deserialize_json(
                data["groupBy"]
            )
        )
    else:
        import typing

        out["group_by"] = typing.cast(
            "capo_appmonetization.types.revenue_summary_dimension.RevenueSummaryDimension",
            "",
        )
    if data.get("totalRevenue") is not None:
        out["total_revenue"] = data["totalRevenue"]
    else:
        out["total_revenue"] = ""
    if data.get("subscriptionRevenue") is not None:
        out["subscription_revenue"] = data["subscriptionRevenue"]
    else:
        out["subscription_revenue"] = ""
    if data.get("usageRevenue") is not None:
        out["usage_revenue"] = data["usageRevenue"]
    else:
        out["usage_revenue"] = ""
    if data.get("groups") is not None:
        import capo_appmonetization.types.revenue_group_list

        out["groups"] = capo_appmonetization.types.revenue_group_list.deserialize_json(
            data["groups"]
        )
    else:
        out["groups"] = []
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
