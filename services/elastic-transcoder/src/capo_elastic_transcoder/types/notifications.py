"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Notifications``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.sns_topic


class Notifications(TypedDict, closed=True):
    progressing: NotRequired["capo_elastic_transcoder.types.sns_topic.SnsTopic"]
    """<p>The Amazon Simple Notification Service (Amazon SNS) topic that you want to notify when Elastic Transcoder has started to process the job.</p>"""
    completed: NotRequired["capo_elastic_transcoder.types.sns_topic.SnsTopic"]
    """<p>The Amazon SNS topic that you want to notify when Elastic Transcoder has finished processing the job.</p>"""
    warning: NotRequired["capo_elastic_transcoder.types.sns_topic.SnsTopic"]
    """<p>The Amazon SNS topic that you want to notify when Elastic Transcoder encounters a warning condition.</p>"""
    error: NotRequired["capo_elastic_transcoder.types.sns_topic.SnsTopic"]
    """<p>The Amazon SNS topic that you want to notify when Elastic Transcoder encounters an error condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Notifications) -> dict:
    out: dict = {}
    if "progressing" in value:
        out["Progressing"] = value["progressing"]
    if "completed" in value:
        out["Completed"] = value["completed"]
    if "warning" in value:
        out["Warning"] = value["warning"]
    if "error" in value:
        out["Error"] = value["error"]
    return out


def _deserialize_json(data: dict) -> Notifications:
    out: Notifications = {}  # type: ignore[typeddict-item]
    if data.get("Progressing") is not None:
        out["progressing"] = data["Progressing"]
    if data.get("Completed") is not None:
        out["completed"] = data["Completed"]
    if data.get("Warning") is not None:
        out["warning"] = data["Warning"]
    if data.get("Error") is not None:
        out["error"] = data["Error"]
    return out
