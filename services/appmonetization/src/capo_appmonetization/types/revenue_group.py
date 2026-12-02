"""Generated from Smithy shape ``com.amazonaws.appmonetization#RevenueGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.count
    import capo_appmonetization.types.group_key


class RevenueGroup(TypedDict, closed=True):
    key: "capo_appmonetization.types.group_key.GroupKey"
    """The value of the groupBy dimension for this row."""
    users: NotRequired["capo_appmonetization.types.count.Count"]
    """The number of users attributed to this group."""
    subscription_revenue: "capo_appmonetization.types.cost_value.CostValue"
    """The subscription revenue for this group."""
    usage_revenue: "capo_appmonetization.types.cost_value.CostValue"
    """The usage-based revenue for this group."""
    total_revenue: "capo_appmonetization.types.cost_value.CostValue"
    """The total revenue for this group."""


# --- restJson1 ser/de ---
def serialize_json(value: RevenueGroup) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    if "users" in value:
        out["users"] = value["users"]
    out["subscriptionRevenue"] = value["subscription_revenue"]
    out["usageRevenue"] = value["usage_revenue"]
    out["totalRevenue"] = value["total_revenue"]
    return out


def deserialize_json(data: dict) -> RevenueGroup:
    out: RevenueGroup = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("users") is not None:
        out["users"] = data["users"]
    if data.get("subscriptionRevenue") is not None:
        out["subscription_revenue"] = data["subscriptionRevenue"]
    else:
        out["subscription_revenue"] = ""
    if data.get("usageRevenue") is not None:
        out["usage_revenue"] = data["usageRevenue"]
    else:
        out["usage_revenue"] = ""
    if data.get("totalRevenue") is not None:
        out["total_revenue"] = data["totalRevenue"]
    else:
        out["total_revenue"] = ""
    return out
