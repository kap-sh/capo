"""Generated from Smithy shape ``com.amazonaws.connect#ContactEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_arn
    import capo_connect.types.export_location
    import capo_connect.types.form_id
    import capo_connect.types.status
    import capo_connect.types.timestamp


class ContactEvaluation(TypedDict, closed=True):
    form_id: NotRequired["capo_connect.types.form_id.FormId"]
    """<p>The <code>FormId</code> of the contact evaluation.</p>"""
    evaluation_arn: NotRequired["capo_connect.types.evaluation_arn.EvaluationArn"]
    """<p>The Amazon Resource Name for the evaluation form. It is always present.</p>"""
    status: NotRequired["capo_connect.types.status.Status"]
    """<p>The status of the evaluation.</p>"""
    start_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time when the evaluation was started, in UTC time.</p>"""
    end_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time when the evaluation was submitted, in UTC time.</p>"""
    delete_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time when the evaluation was deleted, in UTC time.</p>"""
    export_location: NotRequired["capo_connect.types.export_location.ExportLocation"]
    """<p>The path where evaluation was exported.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactEvaluation:
    out: ContactEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("FormId") is not None:
        out["form_id"] = data["FormId"]
    if data.get("EvaluationArn") is not None:
        out["evaluation_arn"] = data["EvaluationArn"]
    if data.get("Status") is not None:
        import capo_connect.types.status

        out["status"] = capo_connect.types.status._deserialize_json(data["Status"])
    if data.get("StartTimestamp") is not None:
        import capo_connect.types.timestamp

        out["start_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["StartTimestamp"]
        )
    if data.get("EndTimestamp") is not None:
        import capo_connect.types.timestamp

        out["end_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["EndTimestamp"]
        )
    if data.get("DeleteTimestamp") is not None:
        import capo_connect.types.timestamp

        out["delete_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["DeleteTimestamp"]
        )
    if data.get("ExportLocation") is not None:
        out["export_location"] = data["ExportLocation"]
    return out
