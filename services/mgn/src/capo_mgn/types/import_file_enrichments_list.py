"""Generated from Smithy shape ``com.amazonaws.mgn#ImportFileEnrichmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.import_file_enrichment

ImportFileEnrichmentsList: TypeAlias = list[
    "capo_mgn.types.import_file_enrichment.ImportFileEnrichment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportFileEnrichmentsList:
    import capo_mgn.types.import_file_enrichment

    out: ImportFileEnrichmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.import_file_enrichment._deserialize_json(item))
    return out
