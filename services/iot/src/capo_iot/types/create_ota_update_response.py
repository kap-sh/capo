"""Generated from Smithy shape ``com.amazonaws.iot#CreateOTAUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_iot_job_arn
    import capo_iot.types.aws_iot_job_id
    import capo_iot.types.ota_update_arn
    import capo_iot.types.ota_update_id
    import capo_iot.types.ota_update_status


class CreateOTAUpdateResponse(TypedDict, closed=True):
    ota_update_id: NotRequired["capo_iot.types.ota_update_id.OTAUpdateId"]
    """<p>The OTA update ID.</p>"""
    aws_iot_job_id: NotRequired["capo_iot.types.aws_iot_job_id.AwsIotJobId"]
    """<p>The IoT job ID associated with the OTA update.</p>"""
    ota_update_arn: NotRequired["capo_iot.types.ota_update_arn.OTAUpdateArn"]
    """<p>The OTA update ARN.</p>"""
    aws_iot_job_arn: NotRequired["capo_iot.types.aws_iot_job_arn.AwsIotJobArn"]
    """<p>The IoT job ARN associated with the OTA update.</p>"""
    ota_update_status: NotRequired["capo_iot.types.ota_update_status.OTAUpdateStatus"]
    """<p>The OTA update status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateOTAUpdateResponse:
    out: CreateOTAUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("otaUpdateId") is not None:
        out["ota_update_id"] = data["otaUpdateId"]
    if data.get("awsIotJobId") is not None:
        out["aws_iot_job_id"] = data["awsIotJobId"]
    if data.get("otaUpdateArn") is not None:
        out["ota_update_arn"] = data["otaUpdateArn"]
    if data.get("awsIotJobArn") is not None:
        out["aws_iot_job_arn"] = data["awsIotJobArn"]
    if data.get("otaUpdateStatus") is not None:
        import capo_iot.types.ota_update_status

        out["ota_update_status"] = capo_iot.types.ota_update_status._deserialize_json(
            data["otaUpdateStatus"]
        )
    return out
