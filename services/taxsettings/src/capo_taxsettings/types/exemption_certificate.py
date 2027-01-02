"""Generated from Smithy shape ``com.amazonaws.taxsettings#ExemptionCertificate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.exemption_document_name
    import capo_taxsettings.types.exemption_file_blob


class ExemptionCertificate(TypedDict, closed=True):
    document_name: (
        "capo_taxsettings.types.exemption_document_name.ExemptionDocumentName"
    )
    """<p>The exemption certificate file name. </p>"""
    document_file: "capo_taxsettings.types.exemption_file_blob.ExemptionFileBlob"
    """<p>The exemption certificate file content. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExemptionCertificate) -> dict:
    out: dict = {}
    out["documentName"] = value["document_name"]
    import capo_taxsettings.types.exemption_file_blob

    out["documentFile"] = capo_taxsettings.types.exemption_file_blob._serialize_json(
        value["document_file"]
    )
    return out
