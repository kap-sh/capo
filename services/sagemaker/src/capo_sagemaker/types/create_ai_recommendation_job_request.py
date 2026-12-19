"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateAIRecommendationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_adapter_source
    import capo_sagemaker.types.ai_entity_name
    import capo_sagemaker.types.ai_model_source
    import capo_sagemaker.types.ai_recommendation_allow_optimization
    import capo_sagemaker.types.ai_recommendation_compute_spec
    import capo_sagemaker.types.ai_recommendation_inference_specification
    import capo_sagemaker.types.ai_recommendation_output_config
    import capo_sagemaker.types.ai_recommendation_performance_target
    import capo_sagemaker.types.ai_resource_identifier
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.tag_list


class CreateAIRecommendationJobRequest(TypedDict, closed=True):
    ai_recommendation_job_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the AI recommendation job. The name must be unique within your Amazon Web Services account in the current Amazon Web Services Region.</p>"""
    model_source: NotRequired["capo_sagemaker.types.ai_model_source.AIModelSource"]
    """<p>The source of the model to optimize. Specify the Amazon S3 location of the model artifacts.</p>"""
    output_config: NotRequired[
        "capo_sagemaker.types.ai_recommendation_output_config.AIRecommendationOutputConfig"
    ]
    """<p>The output configuration for the recommendation job, including the Amazon S3 location for results and an optional model package group where the optimized model is registered.</p>"""
    ai_workload_config_identifier: NotRequired[
        "capo_sagemaker.types.ai_resource_identifier.AIResourceIdentifier"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the AI workload configuration to use for this recommendation job.</p>"""
    performance_target: NotRequired[
        "capo_sagemaker.types.ai_recommendation_performance_target.AIRecommendationPerformanceTarget"
    ]
    """<p>The performance targets for the recommendation job. Specify a constraint on a metric such as time to first token (<code>ttft-ms</code>), <code>throughput</code>, or <code>cost</code>. Where numeric performance targets are enabled, you can also set a <code>Target</code> on the constraint, such as a p90 <code>ttft-ms</code> of at most 300 milliseconds, and the service lists the recommendations that meet it first.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker AI to perform tasks on your behalf. You must use a role in your account.</p>"""
    inference_specification: NotRequired[
        "capo_sagemaker.types.ai_recommendation_inference_specification.AIRecommendationInferenceSpecification"
    ]
    """<p>The inference framework configuration. Specify the framework (such as LMI or vLLM) for the recommendation job.</p>"""
    optimize_model: NotRequired[
        "capo_sagemaker.types.ai_recommendation_allow_optimization.AIRecommendationAllowOptimization"
    ]
    """<p>Whether to allow model optimization techniques such as quantization, speculative decoding, and kernel tuning. The default is <code>true</code>. For a numeric performance target on <code>requests-per-second</code>, model optimization can use your dataset to train a speculative-decoding draft model. Before you set <code>OptimizeModel</code> to <code>true</code> with such a target, create the AIWorkloadConfig with a <code>DatasetConfig</code>. Otherwise, the service rejects the request or the job fails. To run without a dataset, set <code>OptimizeModel</code> to <code>false</code>.</p>"""
    compute_spec: NotRequired[
        "capo_sagemaker.types.ai_recommendation_compute_spec.AIRecommendationComputeSpec"
    ]
    """<p>The compute resource specification for the recommendation job. You can specify up to 3 instance types to consider, and optionally provide capacity reservation configuration. Use <code>ResourceLimits</code> to cap the accelerator devices that a recommended deployment can use on each instance type. To run the job on a SageMaker HyperPod cluster, use <code>ClusterConfig</code>.</p>"""
    adapter_source: NotRequired[
        "capo_sagemaker.types.ai_adapter_source.AIAdapterSource"
    ]
    """<p>The LoRA adapter source for the recommendation job. Specify either a list of model package ARNs or Amazon S3 URIs for your LoRA adapters. When this parameter is absent, the recommendation job runs without LoRA adapter support. With LoRA adapters, a <code>Target</code> on <code>ttft-ms</code>, <code>throughput</code>, or <code>cost</code> isn't applied, and a <code>Target</code> on any other metric is rejected.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>The metadata that you apply to Amazon Web Services resources to help you categorize and organize them.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateAIRecommendationJobRequest) -> dict:
    out: dict = {}
    if "ai_recommendation_job_name" in value:
        out["AIRecommendationJobName"] = value["ai_recommendation_job_name"]
    if "model_source" in value:
        import capo_sagemaker.types.ai_model_source

        out["ModelSource"] = (
            capo_sagemaker.types.ai_model_source.serialize_aws_json_1_1(
                value["model_source"]
            )
        )
    if "output_config" in value:
        import capo_sagemaker.types.ai_recommendation_output_config

        out["OutputConfig"] = (
            capo_sagemaker.types.ai_recommendation_output_config.serialize_aws_json_1_1(
                value["output_config"]
            )
        )
    if "ai_workload_config_identifier" in value:
        out["AIWorkloadConfigIdentifier"] = value["ai_workload_config_identifier"]
    if "performance_target" in value:
        import capo_sagemaker.types.ai_recommendation_performance_target

        out["PerformanceTarget"] = (
            capo_sagemaker.types.ai_recommendation_performance_target.serialize_aws_json_1_1(
                value["performance_target"]
            )
        )
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "inference_specification" in value:
        import capo_sagemaker.types.ai_recommendation_inference_specification

        out["InferenceSpecification"] = (
            capo_sagemaker.types.ai_recommendation_inference_specification.serialize_aws_json_1_1(
                value["inference_specification"]
            )
        )
    if "optimize_model" in value:
        out["OptimizeModel"] = value["optimize_model"]
    if "compute_spec" in value:
        import capo_sagemaker.types.ai_recommendation_compute_spec

        out["ComputeSpec"] = (
            capo_sagemaker.types.ai_recommendation_compute_spec.serialize_aws_json_1_1(
                value["compute_spec"]
            )
        )
    if "adapter_source" in value:
        import capo_sagemaker.types.ai_adapter_source

        out["AdapterSource"] = (
            capo_sagemaker.types.ai_adapter_source.serialize_aws_json_1_1(
                value["adapter_source"]
            )
        )
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateAIRecommendationJobRequest:
    out: CreateAIRecommendationJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("AIRecommendationJobName") is not None:
        out["ai_recommendation_job_name"] = data["AIRecommendationJobName"]
    if data.get("ModelSource") is not None:
        import capo_sagemaker.types.ai_model_source

        out["model_source"] = (
            capo_sagemaker.types.ai_model_source.deserialize_aws_json_1_1(
                data["ModelSource"]
            )
        )
    if data.get("OutputConfig") is not None:
        import capo_sagemaker.types.ai_recommendation_output_config

        out["output_config"] = (
            capo_sagemaker.types.ai_recommendation_output_config.deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("AIWorkloadConfigIdentifier") is not None:
        out["ai_workload_config_identifier"] = data["AIWorkloadConfigIdentifier"]
    if data.get("PerformanceTarget") is not None:
        import capo_sagemaker.types.ai_recommendation_performance_target

        out["performance_target"] = (
            capo_sagemaker.types.ai_recommendation_performance_target.deserialize_aws_json_1_1(
                data["PerformanceTarget"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("InferenceSpecification") is not None:
        import capo_sagemaker.types.ai_recommendation_inference_specification

        out["inference_specification"] = (
            capo_sagemaker.types.ai_recommendation_inference_specification.deserialize_aws_json_1_1(
                data["InferenceSpecification"]
            )
        )
    if data.get("OptimizeModel") is not None:
        out["optimize_model"] = data["OptimizeModel"]
    if data.get("ComputeSpec") is not None:
        import capo_sagemaker.types.ai_recommendation_compute_spec

        out["compute_spec"] = (
            capo_sagemaker.types.ai_recommendation_compute_spec.deserialize_aws_json_1_1(
                data["ComputeSpec"]
            )
        )
    if data.get("AdapterSource") is not None:
        import capo_sagemaker.types.ai_adapter_source

        out["adapter_source"] = (
            capo_sagemaker.types.ai_adapter_source.deserialize_aws_json_1_1(
                data["AdapterSource"]
            )
        )
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
