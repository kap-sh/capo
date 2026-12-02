"""Generated from Smithy shape ``com.amazonaws.assurance#Comment``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.comment_content
    import capo_assurance.types.comment_id
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name
    import capo_assurance.types.task_id


class Comment(TypedDict, closed=True):
    environment: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The name of the governance environment the comment belongs to.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    task_id: NotRequired["capo_assurance.types.task_id.TaskId"]
    """<p>The identifier of the task.</p>"""
    comment_id: "capo_assurance.types.comment_id.CommentId"
    """<p>The unique identifier of the comment.</p>"""
    content: "capo_assurance.types.comment_content.CommentContent"
    """<p>The free-text content of the comment.</p>"""
    added_by: NotRequired["str"]
    """<p>The identity of the principal who added the comment.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the comment was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the comment was last updated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Comment) -> dict:
    out: dict = {}
    out["environment"] = value["environment"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "task_id" in value:
        out["taskId"] = value["task_id"]
    out["commentId"] = value["comment_id"]
    out["content"] = value["content"]
    if "added_by" in value:
        out["addedBy"] = value["added_by"]
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> Comment:
    out: Comment = {}  # type: ignore[typeddict-item]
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
    if data.get("commentId") is not None:
        out["comment_id"] = data["commentId"]
    else:
        out["comment_id"] = ""
    if data.get("content") is not None:
        out["content"] = data["content"]
    else:
        out["content"] = ""
    if data.get("addedBy") is not None:
        out["added_by"] = data["addedBy"]
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out


def redact_sensitive(value: Comment) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
