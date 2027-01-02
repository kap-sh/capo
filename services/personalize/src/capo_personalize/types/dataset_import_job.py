"""Generated from Smithy shape ``com.amazonaws.personalize#DatasetImportJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.boolean
    import capo_personalize.types.data_source
    import capo_personalize.types.date
    import capo_personalize.types.failure_reason
    import capo_personalize.types.import_mode
    import capo_personalize.types.name
    import capo_personalize.types.status


class DatasetImportJob(TypedDict, closed=True):
    job_name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the import job.</p>"""
    dataset_import_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the dataset import job.</p>"""
    dataset_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset that receives the imported data.</p>"""
    data_source: NotRequired["capo_personalize.types.data_source.DataSource"]
    """<p>The Amazon S3 bucket that contains the training data to import.</p>"""
    role_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the IAM role that has permissions to read from the Amazon S3 data source.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the dataset import job.</p> <p>A dataset import job can be in one of the following states:</p> <ul> <li> <p>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED</p> </li> </ul>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The creation date and time (in Unix time) of the dataset import job.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) the dataset was last updated.</p>"""
    failure_reason: NotRequired["capo_personalize.types.failure_reason.FailureReason"]
    """<p>If a dataset import job fails, provides the reason why.</p>"""
    import_mode: NotRequired["capo_personalize.types.import_mode.ImportMode"]
    """<p>The import mode used by the dataset import job to import new records.</p>"""
    publish_attribution_metrics_to_s3: NotRequired[
        "capo_personalize.types.boolean.Boolean"
    ]
    """<p>Whether the job publishes metrics to Amazon S3 for a metric attribution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetImportJob:
    out: DatasetImportJob = {}  # type: ignore[typeddict-item]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("datasetImportJobArn") is not None:
        out["dataset_import_job_arn"] = data["datasetImportJobArn"]
    if data.get("datasetArn") is not None:
        out["dataset_arn"] = data["datasetArn"]
    if data.get("dataSource") is not None:
        import capo_personalize.types.data_source

        out["data_source"] = (
            capo_personalize.types.data_source._deserialize_aws_json_1_1(
                data["dataSource"]
            )
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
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
    if data.get("importMode") is not None:
        import capo_personalize.types.import_mode

        out["import_mode"] = (
            capo_personalize.types.import_mode._deserialize_aws_json_1_1(
                data["importMode"]
            )
        )
    if data.get("publishAttributionMetricsToS3") is not None:
        out["publish_attribution_metrics_to_s3"] = data["publishAttributionMetricsToS3"]
    return out
