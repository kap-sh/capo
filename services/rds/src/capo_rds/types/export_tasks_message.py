"""Generated from Smithy shape ``com.amazonaws.rds#ExportTasksMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.export_tasks_list
    import capo_rds.types.string


class ExportTasksMessage(TypedDict, closed=True):
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>A pagination token that can be used in a later <code>DescribeExportTasks</code> request. A marker is used for pagination to identify the location to begin output for the next response of <code>DescribeExportTasks</code>.</p>"""
    export_tasks: NotRequired["capo_rds.types.export_tasks_list.ExportTasksList"]
    """<p>Information about an export of a snapshot or cluster to Amazon S3.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ExportTasksMessage:
    out: ExportTasksMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_export_tasks = el.find("ExportTasks")
    if child_export_tasks is not None:
        import capo_rds.types.export_tasks_list

        out["export_tasks"] = capo_rds.types.export_tasks_list._deserialize_query(
            child_export_tasks
        )
    return out
