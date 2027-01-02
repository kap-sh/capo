"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppTieredQuota``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.quota_amount
    import capo_appmonetization.types.tiered_price


class AppTieredQuota(TypedDict, closed=True):
    included_quantity: "capo_appmonetization.types.quota_amount.QuotaAmount"
    """The free allowance included with the plan for this metric. May be 0, in which case the metric is tier-priced from the first charged unit."""
    tiered_price: "capo_appmonetization.types.tiered_price.TieredPrice"
    """The tiered price schedule applied to charged usage for this metric."""
    max_quantity: NotRequired["capo_appmonetization.types.quota_amount.QuotaAmount"]
    """Usage at which further entitlement checks for this metric are denied, in whole units per billing period, counting the included allowance. Must be at least includedQuantity (equal is a hard stop at the allowance) and is allowed only on a grant that charges past its allowance. Checked at entitlement time against usage already recorded; one allowed action's quantity is not clamped. Prepaid usage-pack units sit outside it. One cap per billing period. Absent means no cap."""


# --- restJson1 ser/de ---
def _serialize_json(value: AppTieredQuota) -> dict:
    out: dict = {}
    out["includedQuantity"] = value["included_quantity"]
    import capo_appmonetization.types.tiered_price

    out["tieredPrice"] = capo_appmonetization.types.tiered_price._serialize_json(
        value["tiered_price"]
    )
    if "max_quantity" in value:
        out["maxQuantity"] = value["max_quantity"]
    return out


def _deserialize_json(data: dict) -> AppTieredQuota:
    out: AppTieredQuota = {}  # type: ignore[typeddict-item]
    if data.get("includedQuantity") is not None:
        out["included_quantity"] = data["includedQuantity"]
    else:
        out["included_quantity"] = 0
    if data.get("tieredPrice") is not None:
        import capo_appmonetization.types.tiered_price

        out["tiered_price"] = capo_appmonetization.types.tiered_price._deserialize_json(
            data["tieredPrice"]
        )
    else:
        raise DeserializationError("AppTieredQuota.tiered_price required")
    if data.get("maxQuantity") is not None:
        out["max_quantity"] = data["maxQuantity"]
    return out
