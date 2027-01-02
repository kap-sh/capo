"""Generated from Smithy shape ``com.amazonaws.panorama#ListDevicesJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.device_job_list
    import capo_panorama.types.next_token


class ListDevicesJobsResponse(TypedDict, closed=True):
    device_jobs: NotRequired["capo_panorama.types.device_job_list.DeviceJobList"]
    """<p>A list of jobs.</p>"""
    next_token: NotRequired["capo_panorama.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDevicesJobsResponse:
    out: ListDevicesJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceJobs") is not None:
        import capo_panorama.types.device_job_list

        out["device_jobs"] = capo_panorama.types.device_job_list._deserialize_json(
            data["DeviceJobs"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
