"""Generated from Smithy shape ``com.amazonaws.securityir#InvestigationAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.action_type
    import capo_security_ir.types.execution_status
    import capo_security_ir.types.investigation_content
    import capo_security_ir.types.investigation_feedback
    import capo_security_ir.types.investigation_id
    import capo_security_ir.types.investigation_title


class InvestigationAction(TypedDict, closed=True):
    investigation_id: "capo_security_ir.types.investigation_id.InvestigationId"
    """<p>The unique identifier of the investigation to which this action belongs.</p>"""
    action_type: "capo_security_ir.types.action_type.ActionType"
    """<p>The type or category of the investigation action, indicating the nature of the recommended step (e.g., containment, remediation, analysis).</p>"""
    title: "capo_security_ir.types.investigation_title.InvestigationTitle"
    """<p>A brief, descriptive title summarizing the investigation action.</p>"""
    content: "capo_security_ir.types.investigation_content.InvestigationContent"
    """<p>Detailed information about the investigation action, including specific steps, context, and guidance for implementation.</p>"""
    status: "capo_security_ir.types.execution_status.ExecutionStatus"
    """<p>The current status of the investigation action (e.g., pending, in progress, completed, dismissed).</p>"""
    last_updated: "datetime.datetime"
    """<p>The timestamp when the investigation action was last modified or updated.</p>"""
    feedback: NotRequired[
        "capo_security_ir.types.investigation_feedback.InvestigationFeedback"
    ]
    """<p>User feedback associated with this investigation action, including usefulness ratings and comments.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: InvestigationAction) -> dict:
    out: dict = {}
    out["investigationId"] = value["investigation_id"]
    import capo_security_ir.types.action_type

    out["actionType"] = capo_security_ir.types.action_type.serialize_json(
        value["action_type"]
    )
    out["title"] = value["title"]
    out["content"] = value["content"]
    import capo_security_ir.types.execution_status

    out["status"] = capo_security_ir.types.execution_status.serialize_json(
        value["status"]
    )
    import capo_security_ir.types._prelude.timestamp

    out["lastUpdated"] = capo_security_ir.types._prelude.timestamp.serialize_json(
        value["last_updated"]
    )
    if "feedback" in value:
        import capo_security_ir.types.investigation_feedback

        out["feedback"] = capo_security_ir.types.investigation_feedback.serialize_json(
            value["feedback"]
        )
    return out


def deserialize_json(data: dict) -> InvestigationAction:
    out: InvestigationAction = {}  # type: ignore[typeddict-item]
    if data.get("investigationId") is not None:
        out["investigation_id"] = data["investigationId"]
    else:
        out["investigation_id"] = ""
    if data.get("actionType") is not None:
        import capo_security_ir.types.action_type

        out["action_type"] = capo_security_ir.types.action_type.deserialize_json(
            data["actionType"]
        )
    else:
        import typing

        out["action_type"] = typing.cast(
            "capo_security_ir.types.action_type.ActionType", ""
        )
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("content") is not None:
        out["content"] = data["content"]
    else:
        out["content"] = ""
    if data.get("status") is not None:
        import capo_security_ir.types.execution_status

        out["status"] = capo_security_ir.types.execution_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_security_ir.types.execution_status.ExecutionStatus", ""
        )
    if data.get("lastUpdated") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["last_updated"] = (
            capo_security_ir.types._prelude.timestamp.deserialize_json(
                data["lastUpdated"]
            )
        )
    else:
        import datetime

        out["last_updated"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("feedback") is not None:
        import capo_security_ir.types.investigation_feedback

        out["feedback"] = (
            capo_security_ir.types.investigation_feedback.deserialize_json(
                data["feedback"]
            )
        )
    return out
