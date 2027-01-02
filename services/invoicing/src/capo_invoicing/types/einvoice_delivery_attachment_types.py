"""Generated from Smithy shape ``com.amazonaws.invoicing#EinvoiceDeliveryAttachmentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.einvoice_delivery_attachment_type

EinvoiceDeliveryAttachmentTypes: TypeAlias = list[
    "capo_invoicing.types.einvoice_delivery_attachment_type.EinvoiceDeliveryAttachmentType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EinvoiceDeliveryAttachmentTypes) -> list:
    import capo_invoicing.types.einvoice_delivery_attachment_type

    out: list = []
    for item in value:
        out.append(
            capo_invoicing.types.einvoice_delivery_attachment_type._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> EinvoiceDeliveryAttachmentTypes:
    import capo_invoicing.types.einvoice_delivery_attachment_type

    out: EinvoiceDeliveryAttachmentTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.einvoice_delivery_attachment_type._deserialize_aws_json_1_0(
                item
            )
        )
    return out
