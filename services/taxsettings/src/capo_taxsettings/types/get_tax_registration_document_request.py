"""Generated from Smithy shape ``com.amazonaws.taxsettings#GetTaxRegistrationDocumentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.destination_s3_location
    import capo_taxsettings.types.tax_document_metadata


class GetTaxRegistrationDocumentRequest(TypedDict, closed=True):
    destination_s3_location: NotRequired[
        "capo_taxsettings.types.destination_s3_location.DestinationS3Location"
    ]
    """<p>The Amazon S3 bucket that you specify to download your tax documents to.</p>"""
    tax_document_metadata: (
        "capo_taxsettings.types.tax_document_metadata.TaxDocumentMetadata"
    )
    """<p>The metadata for your tax document.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTaxRegistrationDocumentRequest) -> dict:
    out: dict = {}
    if "destination_s3_location" in value:
        import capo_taxsettings.types.destination_s3_location

        out["destinationS3Location"] = (
            capo_taxsettings.types.destination_s3_location._serialize_json(
                value["destination_s3_location"]
            )
        )
    import capo_taxsettings.types.tax_document_metadata

    out["taxDocumentMetadata"] = (
        capo_taxsettings.types.tax_document_metadata._serialize_json(
            value["tax_document_metadata"]
        )
    )
    return out
