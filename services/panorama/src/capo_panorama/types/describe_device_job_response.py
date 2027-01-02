"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeDeviceJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.device_arn
    import capo_panorama.types.device_id
    import capo_panorama.types.device_name
    import capo_panorama.types.device_type
    import capo_panorama.types.image_version
    import capo_panorama.types.job_id
    import capo_panorama.types.job_type
    import capo_panorama.types.update_created_time
    import capo_panorama.types.update_progress


class DescribeDeviceJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_panorama.types.job_id.JobId"]
    """<p>The job's ID.</p>"""
    device_id: NotRequired["capo_panorama.types.device_id.DeviceId"]
    """<p>The device's ID.</p>"""
    device_arn: NotRequired["capo_panorama.types.device_arn.DeviceArn"]
    """<p>The device's ARN.</p>"""
    device_name: NotRequired["capo_panorama.types.device_name.DeviceName"]
    """<p>The device's name.</p>"""
    device_type: NotRequired["capo_panorama.types.device_type.DeviceType"]
    """<p>The device's type.</p>"""
    image_version: NotRequired["capo_panorama.types.image_version.ImageVersion"]
    """<p>For an OTA job, the target version of the device software.</p>"""
    status: NotRequired["capo_panorama.types.update_progress.UpdateProgress"]
    """<p>The job's status.</p>"""
    created_time: NotRequired[
        "capo_panorama.types.update_created_time.UpdateCreatedTime"
    ]
    """<p>When the job was created.</p>"""
    job_type: NotRequired["capo_panorama.types.job_type.JobType"]
    """<p>The job's type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDeviceJobResponse:
    out: DescribeDeviceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("DeviceArn") is not None:
        out["device_arn"] = data["DeviceArn"]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("DeviceType") is not None:
        out["device_type"] = data["DeviceType"]
    if data.get("ImageVersion") is not None:
        out["image_version"] = data["ImageVersion"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.update_created_time

        out["created_time"] = capo_panorama.types.update_created_time._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("JobType") is not None:
        out["job_type"] = data["JobType"]
    return out
