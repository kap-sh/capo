"""Generated from Smithy shape ``com.amazonaws.invoicing#UpdateInvoiceUnitResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_unit_arn_string


class UpdateInvoiceUnitResponse(TypedDict, closed=True):
    invoice_unit_arn: NotRequired[
        "capo_invoicing.types.invoice_unit_arn_string.InvoiceUnitArnString"
    ]
    """<p> The ARN to identify an invoice unit. This information can't be modified or deleted. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateInvoiceUnitResponse:
    out: UpdateInvoiceUnitResponse = {}  # type: ignore[typeddict-item]
    if data.get("InvoiceUnitArn") is not None:
        out["invoice_unit_arn"] = data["InvoiceUnitArn"]
    return out
