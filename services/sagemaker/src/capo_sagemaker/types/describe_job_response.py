"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.job_arn
    import capo_sagemaker.types.job_category
    import capo_sagemaker.types.job_config_document
    import capo_sagemaker.types.job_name
    import capo_sagemaker.types.job_schema_version
    import capo_sagemaker.types.job_secondary_status
    import capo_sagemaker.types.job_secondary_status_transitions
    import capo_sagemaker.types.job_status
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.timestamp


class DescribeJobResponse(TypedDict, closed=True):
    job_name: NotRequired["capo_sagemaker.types.job_name.JobName"]
    """<p>The name of the job.</p>"""
    job_arn: NotRequired["capo_sagemaker.types.job_arn.JobArn"]
    """<p>The Amazon Resource Name (ARN) of the job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role associated with the job.</p>"""
    job_category: NotRequired["capo_sagemaker.types.job_category.JobCategory"]
    """<p>The category of the job.</p>"""
    job_config_schema_version: NotRequired[
        "capo_sagemaker.types.job_schema_version.JobSchemaVersion"
    ]
    """<p>The schema version used for the job configuration document.</p>"""
    job_config_document: NotRequired[
        "capo_sagemaker.types.job_config_document.JobConfigDocument"
    ]
    """<p>The JSON configuration document for the job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the job was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the job was last modified.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the job ended.</p>"""
    job_status: NotRequired["capo_sagemaker.types.job_status.JobStatus"]
    """<p>The current status of the job.</p>"""
    secondary_status: NotRequired[
        "capo_sagemaker.types.job_secondary_status.JobSecondaryStatus"
    ]
    """<p>The detailed secondary status of the job, providing more granular information about the job's progress. Secondary statuses may change between releases.</p>"""
    secondary_status_transitions: NotRequired[
        "capo_sagemaker.types.job_secondary_status_transitions.JobSecondaryStatusTransitions"
    ]
    """<p>A list of secondary status transitions for the job, with timestamps and optional status messages.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the job failed, the reason it failed.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>The tags associated with the job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeJobResponse:
    out: DescribeJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("JobCategory") is not None:
        import capo_sagemaker.types.job_category

        out["job_category"] = (
            capo_sagemaker.types.job_category._deserialize_aws_json_1_1(
                data["JobCategory"]
            )
        )
    if data.get("JobConfigSchemaVersion") is not None:
        out["job_config_schema_version"] = data["JobConfigSchemaVersion"]
    if data.get("JobConfigDocument") is not None:
        out["job_config_document"] = data["JobConfigDocument"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("JobStatus") is not None:
        import capo_sagemaker.types.job_status

        out["job_status"] = capo_sagemaker.types.job_status._deserialize_aws_json_1_1(
            data["JobStatus"]
        )
    if data.get("SecondaryStatus") is not None:
        import capo_sagemaker.types.job_secondary_status

        out["secondary_status"] = (
            capo_sagemaker.types.job_secondary_status._deserialize_aws_json_1_1(
                data["SecondaryStatus"]
            )
        )
    if data.get("SecondaryStatusTransitions") is not None:
        import capo_sagemaker.types.job_secondary_status_transitions

        out["secondary_status_transitions"] = (
            capo_sagemaker.types.job_secondary_status_transitions._deserialize_aws_json_1_1(
                data["SecondaryStatusTransitions"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
