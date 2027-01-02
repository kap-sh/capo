"""Generated from Smithy shape ``com.amazonaws.invoicing#EinvoiceDeliveryDocumentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.einvoice_delivery_document_type

EinvoiceDeliveryDocumentTypes: TypeAlias = list[
    "capo_invoicing.types.einvoice_delivery_document_type.EinvoiceDeliveryDocumentType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EinvoiceDeliveryDocumentTypes) -> list:
    import capo_invoicing.types.einvoice_delivery_document_type

    out: list = []
    for item in value:
        out.append(
            capo_invoicing.types.einvoice_delivery_document_type._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> EinvoiceDeliveryDocumentTypes:
    import capo_invoicing.types.einvoice_delivery_document_type

    out: EinvoiceDeliveryDocumentTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.einvoice_delivery_document_type._deserialize_aws_json_1_0(
                item
            )
        )
    return out
