"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#GetEarthObservationJobOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_geospatial.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_sagemaker_geospatial.types.earth_observation_job_error_details
    import capo_sagemaker_geospatial.types.earth_observation_job_export_status
    import capo_sagemaker_geospatial.types.earth_observation_job_output_bands
    import capo_sagemaker_geospatial.types.earth_observation_job_status
    import capo_sagemaker_geospatial.types.execution_role_arn
    import capo_sagemaker_geospatial.types.export_error_details
    import capo_sagemaker_geospatial.types.input_config_output
    import capo_sagemaker_geospatial.types.job_config_input
    import capo_sagemaker_geospatial.types.kms_key
    import capo_sagemaker_geospatial.types.tags


class GetEarthObservationJobOutput(TypedDict, closed=True):
    arn: "str"
    """<p>The Amazon Resource Name (ARN) of the Earth Observation job.</p>"""
    name: "str"
    """<p>The name of the Earth Observation job.</p>"""
    creation_time: "datetime.datetime"
    """<p>The creation time of the initiated Earth Observation job.</p>"""
    duration_in_seconds: "int"
    """<p>The duration of Earth Observation job, in seconds.</p>"""
    status: "capo_sagemaker_geospatial.types.earth_observation_job_status.EarthObservationJobStatus"
    """<p>The status of a previously initiated Earth Observation job.</p>"""
    kms_key_id: NotRequired["capo_sagemaker_geospatial.types.kms_key.KmsKey"]
    """<p>The Key Management Service key ID for server-side encryption.</p>"""
    input_config: (
        "capo_sagemaker_geospatial.types.input_config_output.InputConfigOutput"
    )
    """<p>Input data for the Earth Observation job.</p>"""
    job_config: "capo_sagemaker_geospatial.types.job_config_input.JobConfigInput"
    """<p>An object containing information about the job configuration.</p>"""
    output_bands: NotRequired[
        "capo_sagemaker_geospatial.types.earth_observation_job_output_bands.EarthObservationJobOutputBands"
    ]
    """<p>Bands available in the output of an operation.</p>"""
    execution_role_arn: NotRequired[
        "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role that you specified for the job.</p>"""
    error_details: NotRequired[
        "capo_sagemaker_geospatial.types.earth_observation_job_error_details.EarthObservationJobErrorDetails"
    ]
    """<p>Details about the errors generated during the Earth Observation job.</p>"""
    export_status: NotRequired[
        "capo_sagemaker_geospatial.types.earth_observation_job_export_status.EarthObservationJobExportStatus"
    ]
    """<p>The status of the Earth Observation job.</p>"""
    export_error_details: NotRequired[
        "capo_sagemaker_geospatial.types.export_error_details.ExportErrorDetails"
    ]
    """<p>Details about the errors generated during ExportEarthObservationJob.</p>"""
    tags: NotRequired["capo_sagemaker_geospatial.types.tags.Tags"]
    """<p>Each tag consists of a key and a value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEarthObservationJobOutput:
    out: GetEarthObservationJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("CreationTime") is not None:
        import datetime

        out["creation_time"] = datetime.datetime.fromisoformat(
            data["CreationTime"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["creation_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = data["DurationInSeconds"]
    else:
        out["duration_in_seconds"] = 0
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = ""
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("InputConfig") is not None:
        import capo_sagemaker_geospatial.types.input_config_output

        out["input_config"] = (
            capo_sagemaker_geospatial.types.input_config_output._deserialize_json(
                data["InputConfig"]
            )
        )
    else:
        raise DeserializationError("GetEarthObservationJobOutput.input_config required")
    if data.get("JobConfig") is not None:
        import capo_sagemaker_geospatial.types.job_config_input

        out["job_config"] = (
            capo_sagemaker_geospatial.types.job_config_input._deserialize_json(
                data["JobConfig"]
            )
        )
    else:
        out["job_config"] = {"$unknown": {"name": ""}}
    if data.get("OutputBands") is not None:
        import capo_sagemaker_geospatial.types.earth_observation_job_output_bands

        out["output_bands"] = (
            capo_sagemaker_geospatial.types.earth_observation_job_output_bands._deserialize_json(
                data["OutputBands"]
            )
        )
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("ErrorDetails") is not None:
        import capo_sagemaker_geospatial.types.earth_observation_job_error_details

        out["error_details"] = (
            capo_sagemaker_geospatial.types.earth_observation_job_error_details._deserialize_json(
                data["ErrorDetails"]
            )
        )
    if data.get("ExportStatus") is not None:
        out["export_status"] = data["ExportStatus"]
    if data.get("ExportErrorDetails") is not None:
        import capo_sagemaker_geospatial.types.export_error_details

        out["export_error_details"] = (
            capo_sagemaker_geospatial.types.export_error_details._deserialize_json(
                data["ExportErrorDetails"]
            )
        )
    if data.get("Tags") is not None:
        import capo_sagemaker_geospatial.types.tags

        out["tags"] = capo_sagemaker_geospatial.types.tags._deserialize_json(
            data["Tags"]
        )
    return out


def _redact_sensitive(value: GetEarthObservationJobOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_config" in value:
        import capo_sagemaker_geospatial.types.input_config_output

        out["input_config"] = (
            capo_sagemaker_geospatial.types.input_config_output._redact_sensitive(
                value["input_config"]
            )
        )
    return out
