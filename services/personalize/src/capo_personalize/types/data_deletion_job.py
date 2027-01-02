"""Generated from Smithy shape ``com.amazonaws.personalize#DataDeletionJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.data_source
    import capo_personalize.types.date
    import capo_personalize.types.failure_reason
    import capo_personalize.types.integer
    import capo_personalize.types.name
    import capo_personalize.types.role_arn
    import capo_personalize.types.status


class DataDeletionJob(TypedDict, closed=True):
    job_name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the data deletion job.</p>"""
    data_deletion_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the data deletion job.</p>"""
    dataset_group_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset group the job deletes records from.</p>"""
    data_source: NotRequired["capo_personalize.types.data_source.DataSource"]
    role_arn: NotRequired["capo_personalize.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that has permissions to read from the Amazon S3 data source.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the data deletion job.</p> <p>A data deletion job can have one of the following statuses:</p> <ul> <li> <p>PENDING > IN_PROGRESS > COMPLETED -or- FAILED</p> </li> </ul>"""
    num_deleted: NotRequired["capo_personalize.types.integer.Integer"]
    """<p>The number of records deleted by a COMPLETED job.</p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The creation date and time (in Unix time) of the data deletion job.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) the data deletion job was last updated.</p>"""
    failure_reason: NotRequired["capo_personalize.types.failure_reason.FailureReason"]
    """<p>If a data deletion job fails, provides the reason why.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataDeletionJob:
    out: DataDeletionJob = {}  # type: ignore[typeddict-item]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("dataDeletionJobArn") is not None:
        out["data_deletion_job_arn"] = data["dataDeletionJobArn"]
    if data.get("datasetGroupArn") is not None:
        out["dataset_group_arn"] = data["datasetGroupArn"]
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
    if data.get("numDeleted") is not None:
        out["num_deleted"] = data["numDeleted"]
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
