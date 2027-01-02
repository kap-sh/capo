"""Generated from Smithy shape ``com.amazonaws.m2#DataSetExportTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_m2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_m2.types.data_set_export_summary
    import capo_m2.types.data_set_task_lifecycle
    import capo_m2.types.identifier


class DataSetExportTask(TypedDict, closed=True):
    task_id: "capo_m2.types.identifier.Identifier"
    """<p>The identifier of the data set export task.</p>"""
    status: "capo_m2.types.data_set_task_lifecycle.DataSetTaskLifecycle"
    """<p>The status of the data set export task.</p>"""
    summary: "capo_m2.types.data_set_export_summary.DataSetExportSummary"
    """<p>A summary of the data set export task.</p>"""
    status_reason: NotRequired["str"]
    """<p>If dataset exports failed, the failure reason will show here.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSetExportTask:
    out: DataSetExportTask = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    else:
        out["task_id"] = ""
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("summary") is not None:
        import capo_m2.types.data_set_export_summary

        out["summary"] = capo_m2.types.data_set_export_summary._deserialize_json(
            data["summary"]
        )
    else:
        raise DeserializationError("DataSetExportTask.summary required")
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
