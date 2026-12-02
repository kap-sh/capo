"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedQuota``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.action_name
    import capo_appmonetization.types.overage_policy
    import capo_appmonetization.types.price
    import capo_appmonetization.types.quota_amount


class RecommendedQuota(TypedDict, closed=True):
    action_name: "capo_appmonetization.types.action_name.ActionName"
    included_quantity: "capo_appmonetization.types.quota_amount.QuotaAmount"
    """The number of units included."""
    overage_policy: "capo_appmonetization.types.overage_policy.OveragePolicy"
    """What happens to usage past the included units."""
    overage_price: NotRequired["capo_appmonetization.types.price.Price"]
    """Price per unit past the included quantity. With APPLY_FIXED_OVERAGE only. Overage is not capped."""


# --- restJson1 ser/de ---
def serialize_json(value: RecommendedQuota) -> dict:
    out: dict = {}
    out["actionName"] = value["action_name"]
    out["includedQuantity"] = value["included_quantity"]
    import capo_appmonetization.types.overage_policy

    out["overagePolicy"] = capo_appmonetization.types.overage_policy.serialize_json(
        value["overage_policy"]
    )
    if "overage_price" in value:
        import capo_appmonetization.types.price

        out["overagePrice"] = capo_appmonetization.types.price.serialize_json(
            value["overage_price"]
        )
    return out


def deserialize_json(data: dict) -> RecommendedQuota:
    out: RecommendedQuota = {}  # type: ignore[typeddict-item]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    else:
        out["action_name"] = ""
    if data.get("includedQuantity") is not None:
        out["included_quantity"] = data["includedQuantity"]
    else:
        out["included_quantity"] = 0
    if data.get("overagePolicy") is not None:
        import capo_appmonetization.types.overage_policy

        out["overage_policy"] = (
            capo_appmonetization.types.overage_policy.deserialize_json(
                data["overagePolicy"]
            )
        )
    else:
        import typing

        out["overage_policy"] = typing.cast(
            "capo_appmonetization.types.overage_policy.OveragePolicy", ""
        )
    if data.get("overagePrice") is not None:
        import capo_appmonetization.types.price

        out["overage_price"] = capo_appmonetization.types.price.deserialize_json(
            data["overagePrice"]
        )
    return out
