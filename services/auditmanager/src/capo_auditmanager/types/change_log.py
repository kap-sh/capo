"""Generated from Smithy shape ``com.amazonaws.auditmanager#ChangeLog``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.action_enum
    import capo_auditmanager.types.iam_arn
    import capo_auditmanager.types.non_empty_string
    import capo_auditmanager.types.object_type_enum
    import capo_auditmanager.types.timestamp


class ChangeLog(TypedDict, closed=True):
    object_type: NotRequired["capo_auditmanager.types.object_type_enum.ObjectTypeEnum"]
    """<p> The object that was changed, such as an assessment, control, or control set. </p>"""
    object_name: NotRequired["capo_auditmanager.types.non_empty_string.NonEmptyString"]
    """<p> The name of the object that changed. This could be the name of an assessment, control, or control set.</p>"""
    action: NotRequired["capo_auditmanager.types.action_enum.ActionEnum"]
    """<p> The action that was performed. </p>"""
    created_at: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p> The time when the action was performed and the changelog record was created. </p>"""
    created_by: NotRequired["capo_auditmanager.types.iam_arn.IamArn"]
    """<p> The user or role that performed the action. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChangeLog:
    out: ChangeLog = {}  # type: ignore[typeddict-item]
    if data.get("objectType") is not None:
        import capo_auditmanager.types.object_type_enum

        out["object_type"] = capo_auditmanager.types.object_type_enum._deserialize_json(
            data["objectType"]
        )
    if data.get("objectName") is not None:
        out["object_name"] = data["objectName"]
    if data.get("action") is not None:
        import capo_auditmanager.types.action_enum

        out["action"] = capo_auditmanager.types.action_enum._deserialize_json(
            data["action"]
        )
    if data.get("createdAt") is not None:
        import capo_auditmanager.types.timestamp

        out["created_at"] = capo_auditmanager.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    return out
