"""Generated from Smithy shape ``com.amazonaws.mgn#ImportFileEnrichmentsIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.import_file_enrichment_job_id

ImportFileEnrichmentsIDsFilter: TypeAlias = list[
    "capo_mgn.types.import_file_enrichment_job_id.ImportFileEnrichmentJobID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImportFileEnrichmentsIDsFilter) -> list:
    return list(value)
