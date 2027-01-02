"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoiceUnitArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_unit_arn_string

InvoiceUnitArns: TypeAlias = list[
    "capo_invoicing.types.invoice_unit_arn_string.InvoiceUnitArnString"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InvoiceUnitArns) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> InvoiceUnitArns:
    return [item for item in data if item is not None]
