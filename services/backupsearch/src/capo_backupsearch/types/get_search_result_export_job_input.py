"""Generated from Smithy shape ``com.amazonaws.backupsearch#GetSearchResultExportJobInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backupsearch.types.generic_id


class GetSearchResultExportJobInput(TypedDict, closed=True):
    export_job_identifier: "capo_backupsearch.types.generic_id.GenericId"
    """<p>This is the unique string that identifies a specific export job.</p> <p>Required for this operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSearchResultExportJobInput) -> dict:
    out: dict = {}
    return out
