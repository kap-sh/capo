"""Generated from Smithy shape ``com.amazonaws.invoicing#GetInvoiceUnitRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.as_of_timestamp
    import capo_invoicing.types.invoice_unit_arn_string


class GetInvoiceUnitRequest(TypedDict, closed=True):
    invoice_unit_arn: (
        "capo_invoicing.types.invoice_unit_arn_string.InvoiceUnitArnString"
    )
    """<p> The ARN to identify an invoice unit. This information can't be modified or deleted. </p>"""
    as_of: NotRequired["capo_invoicing.types.as_of_timestamp.AsOfTimestamp"]
    """<p> The state of an invoice unit at a specified time. You can see legacy invoice units that are currently deleted if the <code>AsOf</code> time is set to before it was deleted. If an <code>AsOf</code> is not provided, the default value is the current time. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetInvoiceUnitRequest) -> dict:
    out: dict = {}
    out["InvoiceUnitArn"] = value["invoice_unit_arn"]
    if "as_of" in value:
        import capo_invoicing.types.as_of_timestamp

        out["AsOf"] = capo_invoicing.types.as_of_timestamp._serialize_aws_json_1_0(
            value["as_of"]
        )
    return out
