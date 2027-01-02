"""Generated from Smithy shape ``com.amazonaws.drs#LifeCycleLastLaunchInitiated``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.job_id
    import capo_drs.types.last_launch_type


class LifeCycleLastLaunchInitiated(TypedDict, closed=True):
    api_call_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time the last Source Server launch was initiated.</p>"""
    job_id: NotRequired["capo_drs.types.job_id.JobID"]
    """<p>The ID of the Job that was used to last launch the Source Server.</p>"""
    type: NotRequired["capo_drs.types.last_launch_type.LastLaunchType"]
    """<p>The Job type that was used to last launch the Source Server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastLaunchInitiated:
    out: LifeCycleLastLaunchInitiated = {}  # type: ignore[typeddict-item]
    if data.get("apiCallDateTime") is not None:
        out["api_call_date_time"] = data["apiCallDateTime"]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
