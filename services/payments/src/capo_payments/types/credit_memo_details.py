"""Generated from Smithy shape ``com.amazonaws.payments#CreditMemoDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payments.types.billing_period
    import capo_payments.types.invoice_id


class CreditMemoDetails(TypedDict, closed=True):
    invoice_id: "capo_payments.types.invoice_id.InvoiceId"
    """<p>The invoice ID that Amazon Web Services Invoicing issued for the credit memo: the document number printed on it, shown in the Amazon Web Services Billing and Cost Management console and returned by the Amazon Web Services Invoicing API as <code>InvoiceId</code>. <code>GetFinancialRecord</code> and <code>BatchGetFinancialRecord</code> also accept it, as <code>invoiceIdentifier</code>.</p>"""
    billing_period: "capo_payments.types.billing_period.BillingPeriod"
    """<p>The billing period the credit memo applies to: the period of the usage it credits.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreditMemoDetails) -> dict:
    out: dict = {}
    out["invoiceId"] = value["invoice_id"]
    import capo_payments.types.billing_period

    out["billingPeriod"] = capo_payments.types.billing_period.serialize_aws_json_1_0(
        value["billing_period"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreditMemoDetails:
    out: CreditMemoDetails = {}  # type: ignore[typeddict-item]
    if data.get("invoiceId") is not None:
        out["invoice_id"] = data["invoiceId"]
    else:
        out["invoice_id"] = ""
    if data.get("billingPeriod") is not None:
        import capo_payments.types.billing_period

        out["billing_period"] = (
            capo_payments.types.billing_period.deserialize_aws_json_1_0(
                data["billingPeriod"]
            )
        )
    else:
        raise DeserializationError("CreditMemoDetails.billing_period required")
    return out
