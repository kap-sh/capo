"""Generated from Smithy shape ``com.amazonaws.mgn#JobLog``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.job_log_event
    import capo_mgn.types.job_log_event_data


class JobLog(TypedDict, closed=True):
    log_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Job log event date and time.</p>"""
    event: NotRequired["capo_mgn.types.job_log_event.JobLogEvent"]
    """<p>Job log event.</p>"""
    event_data: NotRequired["capo_mgn.types.job_log_event_data.JobLogEventData"]
    """<p>Job event data</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobLog:
    out: JobLog = {}  # type: ignore[typeddict-item]
    if data.get("logDateTime") is not None:
        out["log_date_time"] = data["logDateTime"]
    if data.get("event") is not None:
        out["event"] = data["event"]
    if data.get("eventData") is not None:
        import capo_mgn.types.job_log_event_data

        out["event_data"] = capo_mgn.types.job_log_event_data._deserialize_json(
            data["eventData"]
        )
    return out
