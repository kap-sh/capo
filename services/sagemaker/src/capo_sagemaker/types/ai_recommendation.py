"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_benchmark_job_arn
    import capo_sagemaker.types.ai_recommendation_adapter_details
    import capo_sagemaker.types.ai_recommendation_deployment_configuration
    import capo_sagemaker.types.ai_recommendation_estimated_cost
    import capo_sagemaker.types.ai_recommendation_model_details
    import capo_sagemaker.types.ai_recommendation_optimization_detail_list
    import capo_sagemaker.types.ai_recommendation_target_evaluation_list
    import capo_sagemaker.types.expected_performance_list
    import capo_sagemaker.types.string


class AIRecommendation(TypedDict, closed=True):
    recommendation_description: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A description of the recommendation. When an <code>AcceleratorLimits</code> cap keeps the deployment from carrying the workload's concurrency, it names the accelerator devices the instance type needs and the cap. Such a deployment carries less than the workload needs. On a job with a numeric performance target, its <code>concurrency</code> target evaluation is <code>NOT_MET</code> and the service doesn't publish it. On a job without one, the service returns and publishes it like the other recommendations. On a job with a numeric performance target that names its instance types, the first recommendation's description also says, for each named instance type with no recommendation, what happened to it. For example, the instance type was benchmarked and its best values were further from the target, no capacity was available, or the model doesn't fit on it.</p>"""
    optimization_details: NotRequired[
        "capo_sagemaker.types.ai_recommendation_optimization_detail_list.AIRecommendationOptimizationDetailList"
    ]
    """<p>The optimization techniques applied in this recommendation.</p>"""
    model_details: NotRequired[
        "capo_sagemaker.types.ai_recommendation_model_details.AIRecommendationModelDetails"
    ]
    """<p>Details about the model package associated with this recommendation.</p>"""
    deployment_configuration: NotRequired[
        "capo_sagemaker.types.ai_recommendation_deployment_configuration.AIRecommendationDeploymentConfiguration"
    ]
    """<p>The deployment configuration for this recommendation, including the container image, instance type, instance count, and environment variables.</p>"""
    ai_benchmark_job_arn: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_arn.AIBenchmarkJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the benchmark job associated with this recommendation.</p>"""
    expected_performance: NotRequired[
        "capo_sagemaker.types.expected_performance_list.ExpectedPerformanceList"
    ]
    """<p>The expected performance metrics for this recommendation, measured on one model copy at the load for each copy in its <code>ClientSideConcurrency</code> entry. Rates are for each copy. The deployment's rates at full capacity are these values times <code>InstanceCount</code> times <code>CopyCountPerInstance</code>, a projection. A deployment of several copies holds the measured latency when it routes requests as <code>DeploymentConfiguration</code> <code>RoutingConfig</code> says.</p>"""
    adapter_details: NotRequired[
        "capo_sagemaker.types.ai_recommendation_adapter_details.AIRecommendationAdapterDetails"
    ]
    """<p>The LoRA adapter details for this recommendation. This field contains both the model package ARNs and Amazon S3 URIs for each adapter, regardless of which form was originally supplied. This field is absent when the job was created without LoRA adapters.</p>"""
    target_evaluations: NotRequired[
        "capo_sagemaker.types.ai_recommendation_target_evaluation_list.AIRecommendationTargetEvaluationList"
    ]
    """<p>How this recommendation did against each numeric target, one entry per constraint, plus, when the <code>AIWorkloadConfig</code> states a <code>concurrency</code>, or a <code>concurrency_min</code> above 1 without a <code>search_recipe</code>, a last <code>concurrency</code> entry for the concurrency the deployment must carry. It meets the targets when the list is non-empty and every <code>Result</code> is <code>MET</code>. Recommendations that meet every target are listed first, so the job met its targets exactly when the first item does. Present only for jobs with numeric performance targets. A job whose recommendations all fall short of the targets still completes, with no <code>FailureReason</code>. When an <code>AcceleratorLimits</code> cap is why a deployment can't carry the workload's concurrency, its <code>RecommendationDescription</code> names the accelerator devices it needs and the cap.</p>"""
    estimated_cost: NotRequired[
        "capo_sagemaker.types.ai_recommendation_estimated_cost.AIRecommendationEstimatedCost"
    ]
    """<p>What the whole deployment costs at the public on-demand price when the job ran. Present only for jobs with numeric performance targets, and only when the Amazon Web Services Price List returned the instance's price: a price from any other source is never reported, so an instance the Price List doesn't price in the job's Region has no <code>EstimatedCost</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendation) -> dict:
    out: dict = {}
    if "recommendation_description" in value:
        out["RecommendationDescription"] = value["recommendation_description"]
    if "optimization_details" in value:
        import capo_sagemaker.types.ai_recommendation_optimization_detail_list

        out["OptimizationDetails"] = (
            capo_sagemaker.types.ai_recommendation_optimization_detail_list.serialize_aws_json_1_1(
                value["optimization_details"]
            )
        )
    if "model_details" in value:
        import capo_sagemaker.types.ai_recommendation_model_details

        out["ModelDetails"] = (
            capo_sagemaker.types.ai_recommendation_model_details.serialize_aws_json_1_1(
                value["model_details"]
            )
        )
    if "deployment_configuration" in value:
        import capo_sagemaker.types.ai_recommendation_deployment_configuration

        out["DeploymentConfiguration"] = (
            capo_sagemaker.types.ai_recommendation_deployment_configuration.serialize_aws_json_1_1(
                value["deployment_configuration"]
            )
        )
    if "ai_benchmark_job_arn" in value:
        out["AIBenchmarkJobArn"] = value["ai_benchmark_job_arn"]
    if "expected_performance" in value:
        import capo_sagemaker.types.expected_performance_list

        out["ExpectedPerformance"] = (
            capo_sagemaker.types.expected_performance_list.serialize_aws_json_1_1(
                value["expected_performance"]
            )
        )
    if "adapter_details" in value:
        import capo_sagemaker.types.ai_recommendation_adapter_details

        out["AdapterDetails"] = (
            capo_sagemaker.types.ai_recommendation_adapter_details.serialize_aws_json_1_1(
                value["adapter_details"]
            )
        )
    if "target_evaluations" in value:
        import capo_sagemaker.types.ai_recommendation_target_evaluation_list

        out["TargetEvaluations"] = (
            capo_sagemaker.types.ai_recommendation_target_evaluation_list.serialize_aws_json_1_1(
                value["target_evaluations"]
            )
        )
    if "estimated_cost" in value:
        import capo_sagemaker.types.ai_recommendation_estimated_cost

        out["EstimatedCost"] = (
            capo_sagemaker.types.ai_recommendation_estimated_cost.serialize_aws_json_1_1(
                value["estimated_cost"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AIRecommendation:
    out: AIRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationDescription") is not None:
        out["recommendation_description"] = data["RecommendationDescription"]
    if data.get("OptimizationDetails") is not None:
        import capo_sagemaker.types.ai_recommendation_optimization_detail_list

        out["optimization_details"] = (
            capo_sagemaker.types.ai_recommendation_optimization_detail_list.deserialize_aws_json_1_1(
                data["OptimizationDetails"]
            )
        )
    if data.get("ModelDetails") is not None:
        import capo_sagemaker.types.ai_recommendation_model_details

        out["model_details"] = (
            capo_sagemaker.types.ai_recommendation_model_details.deserialize_aws_json_1_1(
                data["ModelDetails"]
            )
        )
    if data.get("DeploymentConfiguration") is not None:
        import capo_sagemaker.types.ai_recommendation_deployment_configuration

        out["deployment_configuration"] = (
            capo_sagemaker.types.ai_recommendation_deployment_configuration.deserialize_aws_json_1_1(
                data["DeploymentConfiguration"]
            )
        )
    if data.get("AIBenchmarkJobArn") is not None:
        out["ai_benchmark_job_arn"] = data["AIBenchmarkJobArn"]
    if data.get("ExpectedPerformance") is not None:
        import capo_sagemaker.types.expected_performance_list

        out["expected_performance"] = (
            capo_sagemaker.types.expected_performance_list.deserialize_aws_json_1_1(
                data["ExpectedPerformance"]
            )
        )
    if data.get("AdapterDetails") is not None:
        import capo_sagemaker.types.ai_recommendation_adapter_details

        out["adapter_details"] = (
            capo_sagemaker.types.ai_recommendation_adapter_details.deserialize_aws_json_1_1(
                data["AdapterDetails"]
            )
        )
    if data.get("TargetEvaluations") is not None:
        import capo_sagemaker.types.ai_recommendation_target_evaluation_list

        out["target_evaluations"] = (
            capo_sagemaker.types.ai_recommendation_target_evaluation_list.deserialize_aws_json_1_1(
                data["TargetEvaluations"]
            )
        )
    if data.get("EstimatedCost") is not None:
        import capo_sagemaker.types.ai_recommendation_estimated_cost

        out["estimated_cost"] = (
            capo_sagemaker.types.ai_recommendation_estimated_cost.deserialize_aws_json_1_1(
                data["EstimatedCost"]
            )
        )
    return out
