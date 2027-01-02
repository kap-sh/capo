"""Generated from Smithy shape ``com.amazonaws.auditmanager#Notification``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_name
    import capo_auditmanager.types.control_set_id
    import capo_auditmanager.types.non_empty_string
    import capo_auditmanager.types.timestamp
    import capo_auditmanager.types.timestamp_uuid
    import capo_auditmanager.types.uuid


class Notification(TypedDict, closed=True):
    id: NotRequired["capo_auditmanager.types.timestamp_uuid.TimestampUUID"]
    """<p> The unique identifier for the notification. </p>"""
    assessment_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the assessment. </p>"""
    assessment_name: NotRequired[
        "capo_auditmanager.types.assessment_name.AssessmentName"
    ]
    """<p> The name of the related assessment. </p>"""
    control_set_id: NotRequired["capo_auditmanager.types.control_set_id.ControlSetId"]
    """<p> The identifier for the control set. </p>"""
    control_set_name: NotRequired[
        "capo_auditmanager.types.non_empty_string.NonEmptyString"
    ]
    """<p> Specifies the name of the control set that the notification is about. </p>"""
    description: NotRequired["capo_auditmanager.types.non_empty_string.NonEmptyString"]
    """<p> The description of the notification. </p>"""
    event_time: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p> The time when the notification was sent. </p>"""
    source: NotRequired["capo_auditmanager.types.non_empty_string.NonEmptyString"]
    """<p> The sender of the notification. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Notification:
    out: Notification = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    if data.get("assessmentName") is not None:
        out["assessment_name"] = data["assessmentName"]
    if data.get("controlSetId") is not None:
        out["control_set_id"] = data["controlSetId"]
    if data.get("controlSetName") is not None:
        out["control_set_name"] = data["controlSetName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("eventTime") is not None:
        import capo_auditmanager.types.timestamp

        out["event_time"] = capo_auditmanager.types.timestamp._deserialize_json(
            data["eventTime"]
        )
    if data.get("source") is not None:
        out["source"] = data["source"]
    return out


def _redact_sensitive(value: Notification) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "assessment_name" in value:
        out["assessment_name"] = "*** Sensitive Data Redacted ***"
    return out
