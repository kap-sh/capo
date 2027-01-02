"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeInferenceRecommendationsJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.endpoint_performances
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.inference_recommendations
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.recommendation_job_arn
    import capo_sagemaker.types.recommendation_job_description
    import capo_sagemaker.types.recommendation_job_input_config
    import capo_sagemaker.types.recommendation_job_name
    import capo_sagemaker.types.recommendation_job_status
    import capo_sagemaker.types.recommendation_job_stopping_conditions
    import capo_sagemaker.types.recommendation_job_type
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class DescribeInferenceRecommendationsJobResponse(TypedDict, closed=True):
    job_name: NotRequired[
        "capo_sagemaker.types.recommendation_job_name.RecommendationJobName"
    ]
    """<p>The name of the job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account.</p>"""
    job_description: NotRequired[
        "capo_sagemaker.types.recommendation_job_description.RecommendationJobDescription"
    ]
    """<p>The job description that you provided when you initiated the job.</p>"""
    job_type: NotRequired[
        "capo_sagemaker.types.recommendation_job_type.RecommendationJobType"
    ]
    """<p>The job type that you provided when you initiated the job.</p>"""
    job_arn: NotRequired[
        "capo_sagemaker.types.recommendation_job_arn.RecommendationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role you provided when you initiated the job.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.recommendation_job_status.RecommendationJobStatus"
    ]
    """<p>The status of the job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp that shows when the job was created.</p>"""
    completion_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that shows when the job completed.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A timestamp that shows when the job was last modified.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the job fails, provides information why the job failed.</p>"""
    input_config: NotRequired[
        "capo_sagemaker.types.recommendation_job_input_config.RecommendationJobInputConfig"
    ]
    """<p>Returns information about the versioned model package Amazon Resource Name (ARN), the traffic pattern, and endpoint configurations you provided when you initiated the job.</p>"""
    stopping_conditions: NotRequired[
        "capo_sagemaker.types.recommendation_job_stopping_conditions.RecommendationJobStoppingConditions"
    ]
    """<p>The stopping conditions that you provided when you initiated the job.</p>"""
    inference_recommendations: NotRequired[
        "capo_sagemaker.types.inference_recommendations.InferenceRecommendations"
    ]
    """<p>The recommendations made by Inference Recommender.</p>"""
    endpoint_performances: NotRequired[
        "capo_sagemaker.types.endpoint_performances.EndpointPerformances"
    ]
    """<p>The performance results from running an Inference Recommender job on an existing endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeInferenceRecommendationsJobResponse:
    out: DescribeInferenceRecommendationsJobResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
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
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("InputConfig") is not None:
        import capo_sagemaker.types.recommendation_job_input_config

        out["input_config"] = (
            capo_sagemaker.types.recommendation_job_input_config._deserialize_aws_json_1_1(
                data["InputConfig"]
            )
        )
    if data.get("StoppingConditions") is not None:
        import capo_sagemaker.types.recommendation_job_stopping_conditions

        out["stopping_conditions"] = (
            capo_sagemaker.types.recommendation_job_stopping_conditions._deserialize_aws_json_1_1(
                data["StoppingConditions"]
            )
        )
    if data.get("InferenceRecommendations") is not None:
        import capo_sagemaker.types.inference_recommendations

        out["inference_recommendations"] = (
            capo_sagemaker.types.inference_recommendations._deserialize_aws_json_1_1(
                data["InferenceRecommendations"]
            )
        )
    if data.get("EndpointPerformances") is not None:
        import capo_sagemaker.types.endpoint_performances

        out["endpoint_performances"] = (
            capo_sagemaker.types.endpoint_performances._deserialize_aws_json_1_1(
                data["EndpointPerformances"]
            )
        )
    return out
