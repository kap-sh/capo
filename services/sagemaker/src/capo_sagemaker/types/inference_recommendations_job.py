"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceRecommendationsJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.model_name
    import capo_sagemaker.types.model_package_arn
    import capo_sagemaker.types.recommendation_job_arn
    import capo_sagemaker.types.recommendation_job_description
    import capo_sagemaker.types.recommendation_job_name
    import capo_sagemaker.types.recommendation_job_status
    import capo_sagemaker.types.recommendation_job_type
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.s3_uri
    import capo_sagemaker.types.timestamp


class InferenceRecommendationsJob(TypedDict, closed=True):
    job_name: NotRequired[
        "capo_sagemaker.types.recommendation_job_name.RecommendationJobName"
    ]
    """<p>The name of the job.</p>"""
    job_description: NotRequired[
        "capo_sagemaker.types.recommendation_job_description.RecommendationJobDescription"
    ]
    """<p>The job description.</p>"""
    job_type: NotRequired[
        "capo_sagemaker.types.recommendation_job_type.RecommendationJobType"
    ]
    """<p>The recommendation job type.</p>"""
    job_arn: NotRequired[
        "capo_sagemaker.types.recommendation_job_arn.RecommendationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the recommendation job.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.recommendation_job_status.RecommendationJobStatus"
    ]
    """<p>The status of the job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp that shows when the job was created.</p>"""
    completion_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that shows when the job completed.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker to perform tasks on your behalf.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A timestamp that shows when the job was last modified.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the job fails, provides information why the job failed.</p>"""
    model_name: NotRequired["capo_sagemaker.types.model_name.ModelName"]
    """<p>The name of the created model.</p>"""
    sample_payload_url: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon Simple Storage Service (Amazon S3) path where the sample payload is stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix).</p>"""
    model_package_version_arn: NotRequired[
        "capo_sagemaker.types.model_package_arn.ModelPackageArn"
    ]
    """<p>The Amazon Resource Name (ARN) of a versioned model package.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceRecommendationsJob:
    out: InferenceRecommendationsJob = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobDescription") is not None:
        out["job_description"] = data["JobDescription"]
    if data.get("JobType") is not None:
        import capo_sagemaker.types.recommendation_job_type

        out["job_type"] = (
            capo_sagemaker.types.recommendation_job_type._deserialize_aws_json_1_1(
                data["JobType"]
            )
        )
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.recommendation_job_status

        out["status"] = (
            capo_sagemaker.types.recommendation_job_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("CompletionTime") is not None:
        import capo_sagemaker.types.timestamp

        out["completion_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["CompletionTime"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("SamplePayloadUrl") is not None:
        out["sample_payload_url"] = data["SamplePayloadUrl"]
    if data.get("ModelPackageVersionArn") is not None:
        out["model_package_version_arn"] = data["ModelPackageVersionArn"]
    return out
