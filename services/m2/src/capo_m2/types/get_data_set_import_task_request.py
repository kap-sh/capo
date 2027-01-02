"""Generated from Smithy shape ``com.amazonaws.m2#GetDataSetImportTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_m2.types.identifier


class GetDataSetImportTaskRequest(TypedDict, closed=True):
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The application identifier.</p>"""
    task_id: "capo_m2.types.identifier.Identifier"
    """<p>The task identifier returned by the <a>CreateDataSetImportTask</a> operation. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataSetImportTaskRequest) -> dict:
    out: dict = {}
    return out
