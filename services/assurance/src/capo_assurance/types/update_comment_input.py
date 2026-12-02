"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateCommentInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.comment_content
    import capo_assurance.types.comment_id
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class UpdateCommentInput(TypedDict, closed=True):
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
    comment_id: "capo_assurance.types.comment_id.CommentId"
    """<p>The unique identifier of the comment.</p>"""
    content: NotRequired["capo_assurance.types.comment_content.CommentContent"]
    """<p>The replacement free-text content of the comment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateCommentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["commentId"] = value["comment_id"]
    if "content" in value:
        out["content"] = value["content"]
    return out


def deserialize_cbor(data: dict) -> UpdateCommentInput:
    out: UpdateCommentInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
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
    if data.get("commentId") is not None:
        out["comment_id"] = data["commentId"]
    else:
        out["comment_id"] = ""
    if data.get("content") is not None:
        out["content"] = data["content"]
    return out


def redact_sensitive(value: UpdateCommentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
