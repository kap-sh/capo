"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxRegistrationDocFile``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.file_blob
    import capo_taxsettings.types.tax_document_name


class TaxRegistrationDocFile(TypedDict, closed=True):
    file_name: "capo_taxsettings.types.tax_document_name.TaxDocumentName"
    """<p>The tax registration document name. </p>"""
    file_content: "capo_taxsettings.types.file_blob.FileBlob"
    """<p>The tax registration document content. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TaxRegistrationDocFile) -> dict:
    out: dict = {}
    out["fileName"] = value["file_name"]
    import capo_taxsettings.types.file_blob

    out["fileContent"] = capo_taxsettings.types.file_blob._serialize_json(
        value["file_content"]
    )
    return out
