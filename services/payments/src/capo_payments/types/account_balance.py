"""Generated from Smithy shape ``com.amazonaws.payments#AccountBalance``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payments.types.currency_amount
    import capo_payments.types.merchant_of_record


class AccountBalance(TypedDict, closed=True):
    amount: "capo_payments.types.currency_amount.CurrencyAmount"
    """<p>The amount, in the currency that the records making up this balance were issued in.</p>"""
    merchant_of_record: "capo_payments.types.merchant_of_record.MerchantOfRecord"
    """<p>The merchant of record that issued the invoices or credit memos that make up this amount.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AccountBalance) -> dict:
    out: dict = {}
    import capo_payments.types.currency_amount

    out["amount"] = capo_payments.types.currency_amount.serialize_aws_json_1_0(
        value["amount"]
    )
    out["merchantOfRecord"] = value["merchant_of_record"]
    return out


def deserialize_aws_json_1_0(data: dict) -> AccountBalance:
    out: AccountBalance = {}  # type: ignore[typeddict-item]
    if data.get("amount") is not None:
        import capo_payments.types.currency_amount

        out["amount"] = capo_payments.types.currency_amount.deserialize_aws_json_1_0(
            data["amount"]
        )
    else:
        raise DeserializationError("AccountBalance.amount required")
    if data.get("merchantOfRecord") is not None:
        out["merchant_of_record"] = data["merchantOfRecord"]
    else:
        out["merchant_of_record"] = ""
    return out
