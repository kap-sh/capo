"""Generated from Smithy shape ``com.amazonaws.payments#Balances``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payments.types.currency_amount


class Balances(TypedDict, closed=True):
    outstanding: "capo_payments.types.currency_amount.CurrencyAmount"
    """<p>The part of the amount that isn't settled and has no settlement in progress. For an invoice, this is what remains to pay. For a credit memo, this is the credit that isn't yet applied. This balance doesn't include <code>processing</code>.</p>"""
    processing: "capo_payments.types.currency_amount.CurrencyAmount"
    """<p>The part of the amount with a settlement in progress, for example a payment that's submitted but not yet confirmed. It moves to <code>settled</code> when the settlement completes, and back to <code>outstanding</code> when the settlement fails. This balance is more than 0 only when the <code>status</code> is <code>PROCESSING</code>.</p>"""
    settled: "capo_payments.types.currency_amount.CurrencyAmount"
    """<p>The part of the amount that is settled. For an invoice, this is the amount paid or covered by credit memos. For a credit memo, this is the amount applied to invoices. This balance is 0 when nothing is settled yet.</p>"""
    canceled: "capo_payments.types.currency_amount.CurrencyAmount"
    """<p>The part of the amount that was canceled and isn't settled, for example when an invoice is voided. When a partly settled record is canceled, it keeps its <code>settled</code> balance, and the rest of the amount moves to <code>canceled</code>. This balance is more than 0 only when the <code>status</code> is <code>CANCELED</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: Balances) -> dict:
    out: dict = {}
    import capo_payments.types.currency_amount

    out["outstanding"] = capo_payments.types.currency_amount.serialize_aws_json_1_0(
        value["outstanding"]
    )
    import capo_payments.types.currency_amount

    out["processing"] = capo_payments.types.currency_amount.serialize_aws_json_1_0(
        value["processing"]
    )
    import capo_payments.types.currency_amount

    out["settled"] = capo_payments.types.currency_amount.serialize_aws_json_1_0(
        value["settled"]
    )
    import capo_payments.types.currency_amount

    out["canceled"] = capo_payments.types.currency_amount.serialize_aws_json_1_0(
        value["canceled"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> Balances:
    out: Balances = {}  # type: ignore[typeddict-item]
    if data.get("outstanding") is not None:
        import capo_payments.types.currency_amount

        out["outstanding"] = (
            capo_payments.types.currency_amount.deserialize_aws_json_1_0(
                data["outstanding"]
            )
        )
    else:
        raise DeserializationError("Balances.outstanding required")
    if data.get("processing") is not None:
        import capo_payments.types.currency_amount

        out["processing"] = (
            capo_payments.types.currency_amount.deserialize_aws_json_1_0(
                data["processing"]
            )
        )
    else:
        raise DeserializationError("Balances.processing required")
    if data.get("settled") is not None:
        import capo_payments.types.currency_amount

        out["settled"] = capo_payments.types.currency_amount.deserialize_aws_json_1_0(
            data["settled"]
        )
    else:
        raise DeserializationError("Balances.settled required")
    if data.get("canceled") is not None:
        import capo_payments.types.currency_amount

        out["canceled"] = capo_payments.types.currency_amount.deserialize_aws_json_1_0(
            data["canceled"]
        )
    else:
        raise DeserializationError("Balances.canceled required")
    return out
