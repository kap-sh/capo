"""Generated from Smithy shape ``com.amazonaws.panorama#DeviceJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.created_time
    import capo_panorama.types.device_id
    import capo_panorama.types.device_name
    import capo_panorama.types.job_id
    import capo_panorama.types.job_type


class DeviceJob(TypedDict, closed=True):
    device_name: NotRequired["capo_panorama.types.device_name.DeviceName"]
    """<p>The name of the target device</p>"""
    device_id: NotRequired["capo_panorama.types.device_id.DeviceId"]
    """<p>The ID of the target device.</p>"""
    job_id: NotRequired["capo_panorama.types.job_id.JobId"]
    """<p>The job's ID.</p>"""
    created_time: NotRequired["capo_panorama.types.created_time.CreatedTime"]
    """<p>When the job was created.</p>"""
    job_type: NotRequired["capo_panorama.types.job_type.JobType"]
    """<p>The job's type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeviceJob:
    out: DeviceJob = {}  # type: ignore[typeddict-item]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.created_time

        out["created_time"] = capo_panorama.types.created_time._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("JobType") is not None:
        out["job_type"] = data["JobType"]
    return out
