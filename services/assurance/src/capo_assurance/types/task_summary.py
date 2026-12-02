"""Generated from Smithy shape ``com.amazonaws.assurance#TaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_id
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name
    import capo_assurance.types.task_id
    import capo_assurance.types.task_priority
    import capo_assurance.types.task_status
    import capo_assurance.types.task_title


class TaskSummary(TypedDict, closed=True):
    environment: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The name of the governance environment the task belongs to.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    task_id: "capo_assurance.types.task_id.TaskId"
    """<p>The identifier of the task.</p>"""
    title: "capo_assurance.types.task_title.TaskTitle"
    """<p>The human-readable title of the task.</p>"""
    status: "capo_assurance.types.task_status.TaskStatus"
    """<p>The current lifecycle state of the task.</p>"""
    created_by: NotRequired["str"]
    """<p>The identity of the principal who created the task.</p>"""
    assessment_id: NotRequired["capo_assurance.types.assessment_id.AssessmentId"]
    """<p>The assessment whose task history this task was reached through. Present when the request selected an assessment.</p>"""
    due_at: NotRequired["datetime.datetime"]
    """<p>The deadline for the task.</p>"""
    priority: NotRequired["capo_assurance.types.task_priority.TaskPriority"]
    """<p>The relative priority of the item.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskSummary) -> dict:
    out: dict = {}
    out["environment"] = value["environment"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["taskId"] = value["task_id"]
    out["title"] = value["title"]
    import capo_assurance.types.task_status

    out["status"] = capo_assurance.types.task_status.serialize_cbor(value["status"])
    if "created_by" in value:
        out["createdBy"] = value["created_by"]
    if "assessment_id" in value:
        out["assessmentId"] = value["assessment_id"]
    if "due_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["dueAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["due_at"]
        )
    if "priority" in value:
        import capo_assurance.types.task_priority

        out["priority"] = capo_assurance.types.task_priority.serialize_cbor(
            value["priority"]
        )
    return out


def deserialize_cbor(data: dict) -> TaskSummary:
    out: TaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    else:
        out["task_id"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.task_status

        out["status"] = capo_assurance.types.task_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_assurance.types.task_status.TaskStatus", "")
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    if data.get("dueAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["due_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["dueAt"]
        )
    if data.get("priority") is not None:
        import capo_assurance.types.task_priority

        out["priority"] = capo_assurance.types.task_priority.deserialize_cbor(
            data["priority"]
        )
    return out
