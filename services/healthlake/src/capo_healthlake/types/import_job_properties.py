"""Generated from Smithy shape ``com.amazonaws.healthlake#ImportJobProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.datastore_id
    import capo_healthlake.types.health_lake_timestamp
    import capo_healthlake.types.iam_role_arn
    import capo_healthlake.types.input_data_config
    import capo_healthlake.types.job_id
    import capo_healthlake.types.job_name
    import capo_healthlake.types.job_progress_report
    import capo_healthlake.types.job_status
    import capo_healthlake.types.message
    import capo_healthlake.types.output_data_config
    import capo_healthlake.types.validation_level


class ImportJobProperties(TypedDict, closed=True):
    job_id: "capo_healthlake.types.job_id.JobId"
    """<p>The import job identifier.</p>"""
    job_name: NotRequired["capo_healthlake.types.job_name.JobName"]
    """<p>The import job name.</p>"""
    job_status: "capo_healthlake.types.job_status.JobStatus"
    """<p>The import job status.</p>"""
    submit_time: "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    """<p>The time the import job was submitted for processing.</p>"""
    end_time: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """<p>The time the import job was completed.</p>"""
    datastore_id: "capo_healthlake.types.datastore_id.DatastoreId"
    """<p>The data store identifier. </p>"""
    input_data_config: "capo_healthlake.types.input_data_config.InputDataConfig"
    """<p>The input data configuration supplied when the import job was created.</p>"""
    job_output_data_config: NotRequired[
        "capo_healthlake.types.output_data_config.OutputDataConfig"
    ]
    job_progress_report: NotRequired[
        "capo_healthlake.types.job_progress_report.JobProgressReport"
    ]
    """<p>Displays the progress of the import job, including total resources scanned, total resources imported, and total size of data imported.</p>"""
    data_access_role_arn: NotRequired["capo_healthlake.types.iam_role_arn.IamRoleArn"]
    """<p>The Amazon Resource Name (ARN) that grants HealthLake access to the input data.</p>"""
    message: NotRequired["capo_healthlake.types.message.Message"]
    """<p>An explanation of any errors that might have occurred during the FHIR import job.</p>"""
    validation_level: NotRequired[
        "capo_healthlake.types.validation_level.ValidationLevel"
    ]
    """<p>The validation level of the import job.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ImportJobProperties:
    out: ImportJobProperties = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobStatus") is not None:
        import capo_healthlake.types.job_status

        out["job_status"] = capo_healthlake.types.job_status._deserialize_aws_json_1_0(
            data["JobStatus"]
        )
    else:
        import typing

        out["job_status"] = typing.cast(
            "capo_healthlake.types.job_status.JobStatus", ""
        )
    if data.get("SubmitTime") is not None:
        import capo_healthlake.types.health_lake_timestamp

        out["submit_time"] = (
            capo_healthlake.types.health_lake_timestamp._deserialize_aws_json_1_0(
                data["SubmitTime"]
            )
        )
    else:
        import datetime

        out["submit_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("EndTime") is not None:
        import capo_healthlake.types.health_lake_timestamp

        out["end_time"] = (
            capo_healthlake.types.health_lake_timestamp._deserialize_aws_json_1_0(
                data["EndTime"]
            )
        )
    if data.get("DatastoreId") is not None:
        out["datastore_id"] = data["DatastoreId"]
    else:
        out["datastore_id"] = ""
    if data.get("InputDataConfig") is not None:
        import capo_healthlake.types.input_data_config

        out["input_data_config"] = (
            capo_healthlake.types.input_data_config._deserialize_aws_json_1_0(
                data["InputDataConfig"]
            )
        )
    else:
        out["input_data_config"] = {"$unknown": {"name": ""}}
    if data.get("JobOutputDataConfig") is not None:
        import capo_healthlake.types.output_data_config

        out["job_output_data_config"] = (
            capo_healthlake.types.output_data_config._deserialize_aws_json_1_0(
                data["JobOutputDataConfig"]
            )
        )
    if data.get("JobProgressReport") is not None:
        import capo_healthlake.types.job_progress_report

        out["job_progress_report"] = (
            capo_healthlake.types.job_progress_report._deserialize_aws_json_1_0(
                data["JobProgressReport"]
            )
        )
    if data.get("DataAccessRoleArn") is not None:
        out["data_access_role_arn"] = data["DataAccessRoleArn"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ValidationLevel") is not None:
        import capo_healthlake.types.validation_level

        out["validation_level"] = (
            capo_healthlake.types.validation_level._deserialize_aws_json_1_0(
                data["ValidationLevel"]
            )
        )
    return out
