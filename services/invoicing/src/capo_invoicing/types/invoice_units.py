"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoiceUnits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_unit

InvoiceUnits: TypeAlias = list["capo_invoicing.types.invoice_unit.InvoiceUnit"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InvoiceUnits:
    import capo_invoicing.types.invoice_unit

    out: InvoiceUnits = []
    for item in data:
        if item is None:
            continue
        out.append(capo_invoicing.types.invoice_unit._deserialize_aws_json_1_0(item))
    return out
