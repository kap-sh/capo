"""Generated from Smithy shape ``com.amazonaws.qapps#Submission``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.q_apps_timestamp
    import capo_qapps.types.uuid


class Submission(TypedDict, closed=True):
    value: NotRequired["object"]
    """<p>The data submitted by the user.</p>"""
    submission_id: NotRequired["capo_qapps.types.uuid.UUID"]
    """<p>The unique identifier of the submission.</p>"""
    timestamp: NotRequired["capo_qapps.types.q_apps_timestamp.QAppsTimestamp"]
    """<p>The date and time when the card is submitted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Submission:
    out: Submission = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("submissionId") is not None:
        out["submission_id"] = data["submissionId"]
    if data.get("timestamp") is not None:
        import capo_qapps.types.q_apps_timestamp

        out["timestamp"] = capo_qapps.types.q_apps_timestamp._deserialize_json(
            data["timestamp"]
        )
    return out
