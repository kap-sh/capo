"""Generated from Smithy shape ``com.amazonaws.assurance#CreateCommentInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.comment_content
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name
    import capo_assurance.types.task_id


class CreateCommentInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    task_id: NotRequired["capo_assurance.types.task_id.TaskId"]
    """<p>The identifier of the task to scope the comment to. Optional.</p>"""
    content: NotRequired["capo_assurance.types.comment_content.CommentContent"]
    """<p>The free-text content of the comment.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateCommentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "task_id" in value:
        out["taskId"] = value["task_id"]
    if "content" in value:
        out["content"] = value["content"]
    return out


def _redact_sensitive(value: CreateCommentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
