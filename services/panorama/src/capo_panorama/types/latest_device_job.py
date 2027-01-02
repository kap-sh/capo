"""Generated from Smithy shape ``com.amazonaws.panorama#LatestDeviceJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.image_version
    import capo_panorama.types.job_type
    import capo_panorama.types.update_progress


class LatestDeviceJob(TypedDict, closed=True):
    image_version: NotRequired["capo_panorama.types.image_version.ImageVersion"]
    """<p>The target version of the device software.</p>"""
    status: NotRequired["capo_panorama.types.update_progress.UpdateProgress"]
    """<p>Status of the latest device job.</p>"""
    job_type: NotRequired["capo_panorama.types.job_type.JobType"]
    """<p>The job's type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LatestDeviceJob:
    out: LatestDeviceJob = {}  # type: ignore[typeddict-item]
    if data.get("ImageVersion") is not None:
        out["image_version"] = data["ImageVersion"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("JobType") is not None:
        out["job_type"] = data["JobType"]
    return out
