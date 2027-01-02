"""Generated from Smithy shape ``com.amazonaws.forecast#DatasetImportJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.data_source
    import capo_forecast.types.error_message
    import capo_forecast.types.import_mode
    import capo_forecast.types.name
    import capo_forecast.types.status
    import capo_forecast.types.timestamp


class DatasetImportJobSummary(TypedDict, closed=True):
    dataset_import_job_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset import job.</p>"""
    dataset_import_job_name: NotRequired["capo_forecast.types.name.Name"]
    """<p>The name of the dataset import job.</p>"""
    data_source: NotRequired["capo_forecast.types.data_source.DataSource"]
    """<p>The location of the training data to import and an Identity and Access Management (IAM) role that Amazon Forecast can assume to access the data. The training data must be stored in an Amazon S3 bucket.</p> <p>If encryption is used, <code>DataSource</code> includes an Key Management Service (KMS) key.</p>"""
    status: NotRequired["capo_forecast.types.status.Status"]
    """<p>The status of the dataset import job. States include:</p> <ul> <li> <p> <code>ACTIVE</code> </p> </li> <li> <p> <code>CREATE_PENDING</code>, <code>CREATE_IN_PROGRESS</code>, <code>CREATE_FAILED</code> </p> </li> <li> <p> <code>DELETE_PENDING</code>, <code>DELETE_IN_PROGRESS</code>, <code>DELETE_FAILED</code> </p> </li> <li> <p> <code>CREATE_STOPPING</code>, <code>CREATE_STOPPED</code> </p> </li> </ul>"""
    message: NotRequired["capo_forecast.types.error_message.ErrorMessage"]
    """<p>If an error occurred, an informational message about the error.</p>"""
    creation_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>When the dataset import job was created.</p>"""
    last_modification_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The last time the resource was modified. The timestamp depends on the status of the job:</p> <ul> <li> <p> <code>CREATE_PENDING</code> - The <code>CreationTime</code>.</p> </li> <li> <p> <code>CREATE_IN_PROGRESS</code> - The current timestamp.</p> </li> <li> <p> <code>CREATE_STOPPING</code> - The current timestamp.</p> </li> <li> <p> <code>CREATE_STOPPED</code> - When the job stopped.</p> </li> <li> <p> <code>ACTIVE</code> or <code>CREATE_FAILED</code> - When the job finished or failed.</p> </li> </ul>"""
    import_mode: NotRequired["capo_forecast.types.import_mode.ImportMode"]
    """<p>The import mode of the dataset import job, FULL or INCREMENTAL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetImportJobSummary:
    out: DatasetImportJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("DatasetImportJobArn") is not None:
        out["dataset_import_job_arn"] = data["DatasetImportJobArn"]
    if data.get("DatasetImportJobName") is not None:
        out["dataset_import_job_name"] = data["DatasetImportJobName"]
    if data.get("DataSource") is not None:
        import capo_forecast.types.data_source

        out["data_source"] = capo_forecast.types.data_source._deserialize_aws_json_1_1(
            data["DataSource"]
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("CreationTime") is not None:
        import capo_forecast.types.timestamp

        out["creation_time"] = capo_forecast.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModificationTime") is not None:
        import capo_forecast.types.timestamp

        out["last_modification_time"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["LastModificationTime"]
            )
        )
    if data.get("ImportMode") is not None:
        import capo_forecast.types.import_mode

        out["import_mode"] = capo_forecast.types.import_mode._deserialize_aws_json_1_1(
            data["ImportMode"]
        )
    return out
