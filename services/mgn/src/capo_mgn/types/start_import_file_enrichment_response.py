"""Generated from Smithy shape ``com.amazonaws.mgn#StartImportFileEnrichmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.import_file_enrichment_job_id


class StartImportFileEnrichmentResponse(TypedDict, closed=True):
    job_id: NotRequired[
        "capo_mgn.types.import_file_enrichment_job_id.ImportFileEnrichmentJobID"
    ]
    """<p>The unique identifier of the import file enrichment job that was started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartImportFileEnrichmentResponse:
    out: StartImportFileEnrichmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    return out
