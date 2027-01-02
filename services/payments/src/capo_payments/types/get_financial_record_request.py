"""Generated from Smithy shape ``com.amazonaws.payments#GetFinancialRecordRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.financial_record_identifier
    import capo_payments.types.invoice_id


class GetFinancialRecordRequest(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_payments.types.financial_record_identifier.FinancialRecordIdentifier"
    ]
    """<p>The ID that Amazon Web Services Payments issued for the financial record, as returned in <code>id</code>.</p>"""
    invoice_identifier: NotRequired["capo_payments.types.invoice_id.InvoiceId"]
    """<p>The invoice ID that Amazon Web Services Invoicing issued for an invoice or a credit memo. The operation returns the record that has this invoice ID.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetFinancialRecordRequest) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["identifier"] = value["identifier"]
    if "invoice_identifier" in value:
        out["invoiceIdentifier"] = value["invoice_identifier"]
    return out
