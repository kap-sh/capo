"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateSoftwareUpdateJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class CreateSoftwareUpdateJobResponse(TypedDict, closed=True):
    iot_job_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The IoT Job ARN corresponding to this update."""
    iot_job_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The IoT Job Id corresponding to this update."""
    platform_software_version: NotRequired["capo_greengrass.types.__string.__string"]
    """The software version installed on the device or devices after the update."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSoftwareUpdateJobResponse:
    out: CreateSoftwareUpdateJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("IotJobArn") is not None:
        out["iot_job_arn"] = data["IotJobArn"]
    if data.get("IotJobId") is not None:
        out["iot_job_id"] = data["IotJobId"]
    if data.get("PlatformSoftwareVersion") is not None:
        out["platform_software_version"] = data["PlatformSoftwareVersion"]
    return out
