"""Generated from Smithy shape ``com.amazonaws.sagemaker#TransformJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.transform_job_arn
    import capo_sagemaker.types.transform_job_name
    import capo_sagemaker.types.transform_job_status


class TransformJobSummary(TypedDict, closed=True):
    transform_job_name: NotRequired[
        "capo_sagemaker.types.transform_job_name.TransformJobName"
    ]
    """<p>The name of the transform job.</p>"""
    transform_job_arn: NotRequired[
        "capo_sagemaker.types.transform_job_arn.TransformJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the transform job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that shows when the transform Job was created.</p>"""
    transform_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Indicates when the transform job ends on compute instances. For successful jobs and stopped jobs, this is the exact time recorded after the results are uploaded. For failed jobs, this is when Amazon SageMaker detected that the job failed.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Indicates when the transform job was last modified.</p>"""
    transform_job_status: NotRequired[
        "capo_sagemaker.types.transform_job_status.TransformJobStatus"
    ]
    """<p>The status of the transform job.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the transform job failed, the reason it failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TransformJobSummary:
    out: TransformJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("TransformJobName") is not None:
        out["transform_job_name"] = data["TransformJobName"]
    if data.get("TransformJobArn") is not None:
        out["transform_job_arn"] = data["TransformJobArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("TransformEndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["transform_end_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["TransformEndTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("TransformJobStatus") is not None:
        import capo_sagemaker.types.transform_job_status

        out["transform_job_status"] = (
            capo_sagemaker.types.transform_job_status._deserialize_aws_json_1_1(
                data["TransformJobStatus"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
