"""Generated from Smithy shape ``com.amazonaws.sagemaker#JobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.job_arn
    import capo_sagemaker.types.job_category
    import capo_sagemaker.types.job_name
    import capo_sagemaker.types.job_secondary_status
    import capo_sagemaker.types.job_status
    import capo_sagemaker.types.timestamp


class JobSummary(TypedDict, closed=True):
    job_arn: NotRequired["capo_sagemaker.types.job_arn.JobArn"]
    """<p>The Amazon Resource Name (ARN) of the job.</p>"""
    job_name: NotRequired["capo_sagemaker.types.job_name.JobName"]
    """<p>The name of the job.</p>"""
    job_category: NotRequired["capo_sagemaker.types.job_category.JobCategory"]
    """<p>The category of the job.</p>"""
    job_status: NotRequired["capo_sagemaker.types.job_status.JobStatus"]
    """<p>The current status of the job.</p>"""
    job_secondary_status: NotRequired[
        "capo_sagemaker.types.job_secondary_status.JobSecondaryStatus"
    ]
    """<p>The secondary status of the job, providing more granular information about the job's progress. Secondary statuses may change between releases.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the job was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the job was last modified.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the job ended.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> JobSummary:
    out: JobSummary = {}  # type: ignore[typeddict-item]
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobCategory") is not None:
        import capo_sagemaker.types.job_category

        out["job_category"] = (
            capo_sagemaker.types.job_category._deserialize_aws_json_1_1(
                data["JobCategory"]
            )
        )
    if data.get("JobStatus") is not None:
        import capo_sagemaker.types.job_status

        out["job_status"] = capo_sagemaker.types.job_status._deserialize_aws_json_1_1(
            data["JobStatus"]
        )
    if data.get("JobSecondaryStatus") is not None:
        import capo_sagemaker.types.job_secondary_status

        out["job_secondary_status"] = (
            capo_sagemaker.types.job_secondary_status._deserialize_aws_json_1_1(
                data["JobSecondaryStatus"]
            )
        )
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
    return out
