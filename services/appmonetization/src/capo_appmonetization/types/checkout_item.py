"""Generated from Smithy shape ``com.amazonaws.appmonetization#CheckoutItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.one_time_price_id


class CheckoutItem(TypedDict, closed=True):
    one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId"
    """The id of the one-time price to buy."""
    quantity: "int"
    """The number of units of the one-time price to buy."""


# --- restJson1 ser/de ---
def _serialize_json(value: CheckoutItem) -> dict:
    out: dict = {}
    out["oneTimePriceId"] = value["one_time_price_id"]
    out["quantity"] = value.get("quantity", 1)
    return out
