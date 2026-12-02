"""Generated from Smithy shape ``com.amazonaws.payments#InvoiceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_payments.types.billing_period
    import capo_payments.types.due_status
    import capo_payments.types.invoice_frequency
    import capo_payments.types.invoice_id
    import capo_payments.types.payment_terms


class InvoiceDetails(TypedDict, closed=True):
    invoice_id: "capo_payments.types.invoice_id.InvoiceId"
    """<p>The invoice ID that Amazon Web Services Invoicing issued for the invoice: the document number printed on it, shown in the Amazon Web Services Billing and Cost Management console and returned by the Amazon Web Services Invoicing API as <code>InvoiceId</code>. <code>GetFinancialRecord</code> and <code>BatchGetFinancialRecord</code> also accept it, as <code>invoiceIdentifier</code>.</p>"""
    due_status: NotRequired["capo_payments.types.due_status.DueStatus"]
    """<p>Whether the invoice is due or past its due date. This member is present only while the invoice's <code>status</code> is <code>OUTSTANDING</code>. It's absent when the <code>status</code> is <code>PROCESSING</code>, <code>SETTLED</code>, or <code>CANCELED</code>. The following values are valid:</p> <ul> <li> <p> <code>DUE</code> – The due date hasn't passed.</p> </li> <li> <p> <code>PAST_DUE</code> – The due date has passed, and the invoice is still outstanding.</p> </li> </ul>"""
    billing_period: "capo_payments.types.billing_period.BillingPeriod"
    """<p>The billing period the invoice covers: the period of the usage it bills.</p>"""
    due_date: "datetime.datetime"
    """<p>The calendar date by which the invoice must be paid, as the timestamp of 00:00:00 UTC on that day. The invoice is past due from the following day.</p>"""
    payment_terms: NotRequired["capo_payments.types.payment_terms.PaymentTerms"]
    """<p>The payment terms for the invoice, as Amazon Web Services Invoicing issued them, such as <code>Net30</code>. The due date follows from these terms. This member is absent when Amazon Web Services Invoicing didn't issue payment terms for the invoice.</p>"""
    invoice_frequency: "capo_payments.types.invoice_frequency.InvoiceFrequency"
    """<p>Whether the invoice was issued once or as part of a billing cycle. The following values are valid:</p> <ul> <li> <p> <code>ONE_TIME</code> – A single invoice that isn't part of a billing cycle.</p> </li> <li> <p> <code>RECURRING</code> – One invoice of a billing cycle, such as your monthly invoice.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: InvoiceDetails) -> dict:
    out: dict = {}
    out["invoiceId"] = value["invoice_id"]
    if "due_status" in value:
        import capo_payments.types.due_status

        out["dueStatus"] = capo_payments.types.due_status.serialize_aws_json_1_0(
            value["due_status"]
        )
    import capo_payments.types.billing_period

    out["billingPeriod"] = capo_payments.types.billing_period.serialize_aws_json_1_0(
        value["billing_period"]
    )
    import capo_payments.types._prelude.timestamp

    out["dueDate"] = capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
        value["due_date"]
    )
    if "payment_terms" in value:
        out["paymentTerms"] = value["payment_terms"]
    import capo_payments.types.invoice_frequency

    out["invoiceFrequency"] = (
        capo_payments.types.invoice_frequency.serialize_aws_json_1_0(
            value["invoice_frequency"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> InvoiceDetails:
    out: InvoiceDetails = {}  # type: ignore[typeddict-item]
    if data.get("invoiceId") is not None:
        out["invoice_id"] = data["invoiceId"]
    else:
        out["invoice_id"] = ""
    if data.get("dueStatus") is not None:
        import capo_payments.types.due_status

        out["due_status"] = capo_payments.types.due_status.deserialize_aws_json_1_0(
            data["dueStatus"]
        )
    if data.get("billingPeriod") is not None:
        import capo_payments.types.billing_period

        out["billing_period"] = (
            capo_payments.types.billing_period.deserialize_aws_json_1_0(
                data["billingPeriod"]
            )
        )
    else:
        raise DeserializationError("InvoiceDetails.billing_period required")
    if data.get("dueDate") is not None:
        import capo_payments.types._prelude.timestamp

        out["due_date"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["dueDate"]
            )
        )
    else:
        import datetime

        out["due_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("paymentTerms") is not None:
        out["payment_terms"] = data["paymentTerms"]
    if data.get("invoiceFrequency") is not None:
        import capo_payments.types.invoice_frequency

        out["invoice_frequency"] = (
            capo_payments.types.invoice_frequency.deserialize_aws_json_1_0(
                data["invoiceFrequency"]
            )
        )
    else:
        import typing

        out["invoice_frequency"] = typing.cast(
            "capo_payments.types.invoice_frequency.InvoiceFrequency", ""
        )
    return out
