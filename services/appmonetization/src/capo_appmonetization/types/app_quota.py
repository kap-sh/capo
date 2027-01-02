"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppQuota``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.overage_policy
    import capo_appmonetization.types.price
    import capo_appmonetization.types.quota_amount
    import capo_appmonetization.types.tiered_overage


class AppQuota(TypedDict, closed=True):
    included_quantity: "capo_appmonetization.types.quota_amount.QuotaAmount"
    """The free allowance included with the plan for this metric."""
    overage_policy: NotRequired[
        "capo_appmonetization.types.overage_policy.OveragePolicy"
    ]
    """How usage beyond the included allowance is handled."""
    overage_price: NotRequired["capo_appmonetization.types.price.Price"]
    """The per-unit price charged for usage beyond the included allowance under a fixed overage policy."""
    tiered_overage: NotRequired[
        "capo_appmonetization.types.tiered_overage.TieredOverage"
    ]
    """The tiered overage schedule applied to usage beyond the included allowance under a tiered overage policy."""
    max_quantity: NotRequired["capo_appmonetization.types.quota_amount.QuotaAmount"]
    """Usage at which further entitlement checks for this metric are denied, in whole units per billing period, counting the included allowance. Must be at least includedQuantity (equal is a hard stop at the allowance) and is allowed only on a grant that charges past its allowance. Checked at entitlement time against usage already recorded; one allowed action's quantity is not clamped. Prepaid usage-pack units sit outside it. One cap per billing period. Absent means no cap."""


# --- restJson1 ser/de ---
def _serialize_json(value: AppQuota) -> dict:
    out: dict = {}
    out["includedQuantity"] = value["included_quantity"]
    if "overage_policy" in value:
        import capo_appmonetization.types.overage_policy

        out["overagePolicy"] = (
            capo_appmonetization.types.overage_policy._serialize_json(
                value["overage_policy"]
            )
        )
    if "overage_price" in value:
        import capo_appmonetization.types.price

        out["overagePrice"] = capo_appmonetization.types.price._serialize_json(
            value["overage_price"]
        )
    if "tiered_overage" in value:
        import capo_appmonetization.types.tiered_overage

        out["tieredOverage"] = (
            capo_appmonetization.types.tiered_overage._serialize_json(
                value["tiered_overage"]
            )
        )
    if "max_quantity" in value:
        out["maxQuantity"] = value["max_quantity"]
    return out


def _deserialize_json(data: dict) -> AppQuota:
    out: AppQuota = {}  # type: ignore[typeddict-item]
    if data.get("includedQuantity") is not None:
        out["included_quantity"] = data["includedQuantity"]
    else:
        out["included_quantity"] = 0
    if data.get("overagePolicy") is not None:
        import capo_appmonetization.types.overage_policy

        out["overage_policy"] = (
            capo_appmonetization.types.overage_policy._deserialize_json(
                data["overagePolicy"]
            )
        )
    if data.get("overagePrice") is not None:
        import capo_appmonetization.types.price

        out["overage_price"] = capo_appmonetization.types.price._deserialize_json(
            data["overagePrice"]
        )
    if data.get("tieredOverage") is not None:
        import capo_appmonetization.types.tiered_overage

        out["tiered_overage"] = (
            capo_appmonetization.types.tiered_overage._deserialize_json(
                data["tieredOverage"]
            )
        )
    if data.get("maxQuantity") is not None:
        out["max_quantity"] = data["maxQuantity"]
    return out
