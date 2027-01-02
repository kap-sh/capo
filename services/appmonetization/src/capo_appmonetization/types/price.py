"""Generated from Smithy shape ``com.amazonaws.appmonetization#Price``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.currency_code
    import capo_appmonetization.types.price_amount


class Price(TypedDict, closed=True):
    currency_code: "capo_appmonetization.types.currency_code.CurrencyCode"
    """The ISO 4217 currency code (three uppercase letters, for example, "USD")."""
    amount: "capo_appmonetization.types.price_amount.PriceAmount"
    """An arbitrary-precision decimal represented as a string (for example, "9.99")."""


# --- restJson1 ser/de ---
def _serialize_json(value: Price) -> dict:
    out: dict = {}
    out["currencyCode"] = value["currency_code"]
    out["amount"] = value["amount"]
    return out


def _deserialize_json(data: dict) -> Price:
    out: Price = {}  # type: ignore[typeddict-item]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    else:
        out["currency_code"] = ""
    if data.get("amount") is not None:
        out["amount"] = data["amount"]
    else:
        out["amount"] = ""
    return out
