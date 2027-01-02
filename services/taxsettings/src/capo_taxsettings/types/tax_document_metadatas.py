"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxDocumentMetadatas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_taxsettings.types.tax_document_metadata

TaxDocumentMetadatas: TypeAlias = list[
    "capo_taxsettings.types.tax_document_metadata.TaxDocumentMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaxDocumentMetadatas:
    import capo_taxsettings.types.tax_document_metadata

    out: TaxDocumentMetadatas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_taxsettings.types.tax_document_metadata._deserialize_json(item))
    return out
