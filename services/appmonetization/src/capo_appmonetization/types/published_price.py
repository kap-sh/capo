"""Generated from Smithy shape ``com.amazonaws.appmonetization#PublishedPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.currency_code
    import capo_appmonetization.types.price_amount


class PublishedPrice(TypedDict, closed=True):
    currency_code: "capo_appmonetization.types.currency_code.CurrencyCode"
    """The currency of the price. USD only: another currencyCode is rejected."""
    amount: "capo_appmonetization.types.price_amount.PriceAmount"
    """The price amount."""


# --- restJson1 ser/de ---
def _serialize_json(value: PublishedPrice) -> dict:
    out: dict = {}
    out["currencyCode"] = value["currency_code"]
    out["amount"] = value["amount"]
    return out
