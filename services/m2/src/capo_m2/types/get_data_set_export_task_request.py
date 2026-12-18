"""Generated from Smithy shape ``com.amazonaws.m2#GetDataSetExportTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_m2.types.identifier


class GetDataSetExportTaskRequest(TypedDict, closed=True):
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The application identifier.</p>"""
    task_id: "capo_m2.types.identifier.Identifier"
    """<p>The task identifier returned by the <a>CreateDataSetExportTask</a> operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDataSetExportTaskRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDataSetExportTaskRequest:
    out: GetDataSetExportTaskRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    else:
        out["task_id"] = ""
    return out
