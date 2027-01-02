"""Generated from Smithy shape ``com.amazonaws.devicefarm#MonetaryAmount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.currency_code
    import capo_device_farm.types.double


class MonetaryAmount(TypedDict, closed=True):
    amount: NotRequired["capo_device_farm.types.double.Double"]
    """<p>The numerical amount of an offering or transaction.</p>"""
    currency_code: NotRequired["capo_device_farm.types.currency_code.CurrencyCode"]
    """<p>The currency code of a monetary amount. For example, <code>USD</code> means U.S. dollars.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonetaryAmount:
    out: MonetaryAmount = {}  # type: ignore[typeddict-item]
    if data.get("amount") is not None:
        out["amount"] = float(data["amount"])
    if data.get("currencyCode") is not None:
        import capo_device_farm.types.currency_code

        out["currency_code"] = (
            capo_device_farm.types.currency_code._deserialize_aws_json_1_1(
                data["currencyCode"]
            )
        )
    return out
