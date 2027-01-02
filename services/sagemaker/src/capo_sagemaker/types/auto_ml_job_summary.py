"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_failure_reason
    import capo_sagemaker.types.auto_ml_job_arn
    import capo_sagemaker.types.auto_ml_job_name
    import capo_sagemaker.types.auto_ml_job_secondary_status
    import capo_sagemaker.types.auto_ml_job_status
    import capo_sagemaker.types.auto_ml_partial_failure_reasons
    import capo_sagemaker.types.timestamp


class AutoMLJobSummary(TypedDict, closed=True):
    auto_ml_job_name: NotRequired["capo_sagemaker.types.auto_ml_job_name.AutoMLJobName"]
    """<p>The name of the AutoML job you are requesting.</p>"""
    auto_ml_job_arn: NotRequired["capo_sagemaker.types.auto_ml_job_arn.AutoMLJobArn"]
    """<p>The ARN of the AutoML job.</p>"""
    auto_ml_job_status: NotRequired[
        "capo_sagemaker.types.auto_ml_job_status.AutoMLJobStatus"
    ]
    """<p>The status of the AutoML job.</p>"""
    auto_ml_job_secondary_status: NotRequired[
        "capo_sagemaker.types.auto_ml_job_secondary_status.AutoMLJobSecondaryStatus"
    ]
    """<p>The secondary status of the AutoML job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the AutoML job was created.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The end time of an AutoML job.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the AutoML job was last modified.</p>"""
    failure_reason: NotRequired[
        "capo_sagemaker.types.auto_ml_failure_reason.AutoMLFailureReason"
    ]
    """<p>The failure reason of an AutoML job.</p>"""
    partial_failure_reasons: NotRequired[
        "capo_sagemaker.types.auto_ml_partial_failure_reasons.AutoMLPartialFailureReasons"
    ]
    """<p>The list of reasons for partial failures within an AutoML job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLJobSummary:
    out: AutoMLJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("AutoMLJobName") is not None:
        out["auto_ml_job_name"] = data["AutoMLJobName"]
    if data.get("AutoMLJobArn") is not None:
        out["auto_ml_job_arn"] = data["AutoMLJobArn"]
    if data.get("AutoMLJobStatus") is not None:
        import capo_sagemaker.types.auto_ml_job_status

        out["auto_ml_job_status"] = (
            capo_sagemaker.types.auto_ml_job_status._deserialize_aws_json_1_1(
                data["AutoMLJobStatus"]
            )
        )
    if data.get("AutoMLJobSecondaryStatus") is not None:
        import capo_sagemaker.types.auto_ml_job_secondary_status

        out["auto_ml_job_secondary_status"] = (
            capo_sagemaker.types.auto_ml_job_secondary_status._deserialize_aws_json_1_1(
                data["AutoMLJobSecondaryStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("PartialFailureReasons") is not None:
        import capo_sagemaker.types.auto_ml_partial_failure_reasons

        out["partial_failure_reasons"] = (
            capo_sagemaker.types.auto_ml_partial_failure_reasons._deserialize_aws_json_1_1(
                data["PartialFailureReasons"]
            )
        )
    return out
