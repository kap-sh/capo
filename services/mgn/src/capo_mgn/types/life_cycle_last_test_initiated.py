"""Generated from Smithy shape ``com.amazonaws.mgn#LifeCycleLastTestInitiated``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.job_id


class LifeCycleLastTestInitiated(TypedDict, closed=True):
    api_call_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Lifecycle last Test initiated API call date and time.</p>"""
    job_id: NotRequired["capo_mgn.types.job_id.JobID"]
    """<p>Lifecycle last Test initiated Job ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastTestInitiated:
    out: LifeCycleLastTestInitiated = {}  # type: ignore[typeddict-item]
    if data.get("apiCallDateTime") is not None:
        out["api_call_date_time"] = data["apiCallDateTime"]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    return out
