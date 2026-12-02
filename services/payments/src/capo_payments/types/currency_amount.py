"""Generated from Smithy shape ``com.amazonaws.payments#CurrencyAmount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payments.types.currency_code
    import capo_payments.types.decimal_string


class CurrencyAmount(TypedDict, closed=True):
    value: "capo_payments.types.decimal_string.DecimalString"
    """<p>The amount, as a decimal string, such as <code>10.99</code>. The number of decimal places can differ between amounts, for example <code>0.0</code> and <code>1000.24</code>.</p>"""
    currency: "capo_payments.types.currency_code.CurrencyCode"
    """<p>The ISO 4217 currency code for the amount (for example, <code>USD</code>).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CurrencyAmount) -> dict:
    out: dict = {}
    out["value"] = value["value"]
    out["currency"] = value["currency"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CurrencyAmount:
    out: CurrencyAmount = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("currency") is not None:
        out["currency"] = data["currency"]
    else:
        out["currency"] = ""
    return out
