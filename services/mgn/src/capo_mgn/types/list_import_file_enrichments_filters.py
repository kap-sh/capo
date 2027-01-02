"""Generated from Smithy shape ``com.amazonaws.mgn#ListImportFileEnrichmentsFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.import_file_enrichments_i_ds_filter


class ListImportFileEnrichmentsFilters(TypedDict, closed=True):
    job_i_ds: NotRequired[
        "capo_mgn.types.import_file_enrichments_i_ds_filter.ImportFileEnrichmentsIDsFilter"
    ]
    """<p>A list of job IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListImportFileEnrichmentsFilters) -> dict:
    out: dict = {}
    if "job_i_ds" in value:
        import capo_mgn.types.import_file_enrichments_i_ds_filter

        out["jobIDs"] = (
            capo_mgn.types.import_file_enrichments_i_ds_filter._serialize_json(
                value["job_i_ds"]
            )
        )
    return out
