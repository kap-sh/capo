"""Generated from Smithy shape ``com.amazonaws.personalize#DatasetExportJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.dataset_export_job_output
    import capo_personalize.types.date
    import capo_personalize.types.failure_reason
    import capo_personalize.types.ingestion_mode
    import capo_personalize.types.name
    import capo_personalize.types.status


class DatasetExportJob(TypedDict, closed=True):
    job_name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the export job.</p>"""
    dataset_export_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset export job.</p>"""
    dataset_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset to export.</p>"""
    ingestion_mode: NotRequired["capo_personalize.types.ingestion_mode.IngestionMode"]
    """<p>The data to export, based on how you imported the data. You can choose to export <code>BULK</code> data that you imported using a dataset import job, <code>PUT</code> data that you imported incrementally (using the console, PutEvents, PutUsers and PutItems operations), or <code>ALL</code> for both types. The default value is <code>PUT</code>. </p>"""
    role_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the IAM service role that has permissions to add data to your output Amazon S3 bucket.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the dataset export job.</p> <p>A dataset export job can be in one of the following states:</p> <ul> <li> <p>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED</p> </li> </ul>"""
    job_output: NotRequired[
        "capo_personalize.types.dataset_export_job_output.DatasetExportJobOutput"
    ]
    """<p>The path to the Amazon S3 bucket where the job's output is stored. For example:</p> <p> <code>s3://bucket-name/folder-name/</code> </p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The creation date and time (in Unix time) of the dataset export job.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) the status of the dataset export job was last updated.</p>"""
    failure_reason: NotRequired["capo_personalize.types.failure_reason.FailureReason"]
    """<p>If a dataset export job fails, provides the reason why.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetExportJob:
    out: DatasetExportJob = {}  # type: ignore[typeddict-item]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("datasetExportJobArn") is not None:
        out["dataset_export_job_arn"] = data["datasetExportJobArn"]
    if data.get("datasetArn") is not None:
        out["dataset_arn"] = data["datasetArn"]
    if data.get("ingestionMode") is not None:
        import capo_personalize.types.ingestion_mode

        out["ingestion_mode"] = (
            capo_personalize.types.ingestion_mode._deserialize_aws_json_1_1(
                data["ingestionMode"]
            )
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("jobOutput") is not None:
        import capo_personalize.types.dataset_export_job_output

        out["job_output"] = (
            capo_personalize.types.dataset_export_job_output._deserialize_aws_json_1_1(
                data["jobOutput"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
