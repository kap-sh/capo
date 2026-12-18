"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ListDevicesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.job_id
    import capo_snow_device_management.types.max_results
    import capo_snow_device_management.types.next_token


class ListDevicesInput(TypedDict, closed=True):
    job_id: NotRequired["capo_snow_device_management.types.job_id.JobId"]
    """<p>The ID of the job used to order the device.</p>"""
    max_results: NotRequired["capo_snow_device_management.types.max_results.MaxResults"]
    """<p>The maximum number of devices to list per page.</p>"""
    next_token: NotRequired["capo_snow_device_management.types.next_token.NextToken"]
    """<p>A pagination token to continue to the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDevicesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDevicesInput:
    out: ListDevicesInput = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
