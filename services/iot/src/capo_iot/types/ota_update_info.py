"""Generated from Smithy shape ``com.amazonaws.iot#OTAUpdateInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.additional_parameter_map
    import capo_iot.types.aws_iot_job_arn
    import capo_iot.types.aws_iot_job_id
    import capo_iot.types.aws_job_executions_rollout_config
    import capo_iot.types.aws_job_presigned_url_config
    import capo_iot.types.date_type
    import capo_iot.types.error_info
    import capo_iot.types.ota_update_arn
    import capo_iot.types.ota_update_description
    import capo_iot.types.ota_update_files
    import capo_iot.types.ota_update_id
    import capo_iot.types.ota_update_status
    import capo_iot.types.protocols
    import capo_iot.types.target_selection
    import capo_iot.types.targets


class OTAUpdateInfo(TypedDict, closed=True):
    ota_update_id: NotRequired["capo_iot.types.ota_update_id.OTAUpdateId"]
    """<p>The OTA update ID.</p>"""
    ota_update_arn: NotRequired["capo_iot.types.ota_update_arn.OTAUpdateArn"]
    """<p>The OTA update ARN.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date when the OTA update was created.</p>"""
    last_modified_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date when the OTA update was last updated.</p>"""
    description: NotRequired[
        "capo_iot.types.ota_update_description.OTAUpdateDescription"
    ]
    """<p>A description of the OTA update.</p>"""
    targets: NotRequired["capo_iot.types.targets.Targets"]
    """<p>The targets of the OTA update.</p>"""
    protocols: NotRequired["capo_iot.types.protocols.Protocols"]
    """<p>The protocol used to transfer the OTA update image. Valid values are [HTTP], [MQTT], [HTTP, MQTT]. When both HTTP and MQTT are specified, the target device can choose the protocol.</p>"""
    aws_job_executions_rollout_config: NotRequired[
        "capo_iot.types.aws_job_executions_rollout_config.AwsJobExecutionsRolloutConfig"
    ]
    """<p>Configuration for the rollout of OTA updates.</p>"""
    aws_job_presigned_url_config: NotRequired[
        "capo_iot.types.aws_job_presigned_url_config.AwsJobPresignedUrlConfig"
    ]
    """<p>Configuration information for pre-signed URLs. Valid when <code>protocols</code> contains HTTP.</p>"""
    target_selection: NotRequired["capo_iot.types.target_selection.TargetSelection"]
    """<p>Specifies whether the OTA update will continue to run (CONTINUOUS), or will be complete after all those things specified as targets have completed the OTA update (SNAPSHOT). If continuous, the OTA update may also be run on a thing when a change is detected in a target. For example, an OTA update will run on a thing when the thing is added to a target group, even after the OTA update was completed by all things originally in the group. </p>"""
    ota_update_files: NotRequired["capo_iot.types.ota_update_files.OTAUpdateFiles"]
    """<p>A list of files associated with the OTA update.</p>"""
    ota_update_status: NotRequired["capo_iot.types.ota_update_status.OTAUpdateStatus"]
    """<p>The status of the OTA update.</p>"""
    aws_iot_job_id: NotRequired["capo_iot.types.aws_iot_job_id.AwsIotJobId"]
    """<p>The IoT job ID associated with the OTA update.</p>"""
    aws_iot_job_arn: NotRequired["capo_iot.types.aws_iot_job_arn.AwsIotJobArn"]
    """<p>The IoT job ARN associated with the OTA update.</p>"""
    error_info: NotRequired["capo_iot.types.error_info.ErrorInfo"]
    """<p>Error information associated with the OTA update.</p>"""
    additional_parameters: NotRequired[
        "capo_iot.types.additional_parameter_map.AdditionalParameterMap"
    ]
    """<p>A collection of name/value pairs</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OTAUpdateInfo:
    out: OTAUpdateInfo = {}  # type: ignore[typeddict-item]
    if data.get("otaUpdateId") is not None:
        out["ota_update_id"] = data["otaUpdateId"]
    if data.get("otaUpdateArn") is not None:
        out["ota_update_arn"] = data["otaUpdateArn"]
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.date_type

        out["last_modified_date"] = capo_iot.types.date_type._deserialize_json(
            data["lastModifiedDate"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("targets") is not None:
        import capo_iot.types.targets

        out["targets"] = capo_iot.types.targets._deserialize_json(data["targets"])
    if data.get("protocols") is not None:
        import capo_iot.types.protocols

        out["protocols"] = capo_iot.types.protocols._deserialize_json(data["protocols"])
    if data.get("awsJobExecutionsRolloutConfig") is not None:
        import capo_iot.types.aws_job_executions_rollout_config

        out["aws_job_executions_rollout_config"] = (
            capo_iot.types.aws_job_executions_rollout_config._deserialize_json(
                data["awsJobExecutionsRolloutConfig"]
            )
        )
    if data.get("awsJobPresignedUrlConfig") is not None:
        import capo_iot.types.aws_job_presigned_url_config

        out["aws_job_presigned_url_config"] = (
            capo_iot.types.aws_job_presigned_url_config._deserialize_json(
                data["awsJobPresignedUrlConfig"]
            )
        )
    if data.get("targetSelection") is not None:
        import capo_iot.types.target_selection

        out["target_selection"] = capo_iot.types.target_selection._deserialize_json(
            data["targetSelection"]
        )
    if data.get("otaUpdateFiles") is not None:
        import capo_iot.types.ota_update_files

        out["ota_update_files"] = capo_iot.types.ota_update_files._deserialize_json(
            data["otaUpdateFiles"]
        )
    if data.get("otaUpdateStatus") is not None:
        import capo_iot.types.ota_update_status

        out["ota_update_status"] = capo_iot.types.ota_update_status._deserialize_json(
            data["otaUpdateStatus"]
        )
    if data.get("awsIotJobId") is not None:
        out["aws_iot_job_id"] = data["awsIotJobId"]
    if data.get("awsIotJobArn") is not None:
        out["aws_iot_job_arn"] = data["awsIotJobArn"]
    if data.get("errorInfo") is not None:
        import capo_iot.types.error_info

        out["error_info"] = capo_iot.types.error_info._deserialize_json(
            data["errorInfo"]
        )
    if data.get("additionalParameters") is not None:
        import capo_iot.types.additional_parameter_map

        out["additional_parameters"] = (
            capo_iot.types.additional_parameter_map._deserialize_json(
                data["additionalParameters"]
            )
        )
    return out
