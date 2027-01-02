"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeModelExplainabilityJobDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_explainability_app_specification
    import capo_sagemaker.types.model_explainability_baseline_config
    import capo_sagemaker.types.model_explainability_job_input
    import capo_sagemaker.types.monitoring_job_definition_arn
    import capo_sagemaker.types.monitoring_job_definition_name
    import capo_sagemaker.types.monitoring_network_config
    import capo_sagemaker.types.monitoring_output_config
    import capo_sagemaker.types.monitoring_resources
    import capo_sagemaker.types.monitoring_stopping_condition
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class DescribeModelExplainabilityJobDefinitionResponse(TypedDict, closed=True):
    job_definition_arn: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_arn.MonitoringJobDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model explainability job.</p>"""
    job_definition_name: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_name.MonitoringJobDefinitionName"
    ]
    """<p>The name of the explainability job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the model explainability job was created.</p>"""
    model_explainability_baseline_config: NotRequired[
        "capo_sagemaker.types.model_explainability_baseline_config.ModelExplainabilityBaselineConfig"
    ]
    """<p>The baseline configuration for a model explainability job.</p>"""
    model_explainability_app_specification: NotRequired[
        "capo_sagemaker.types.model_explainability_app_specification.ModelExplainabilityAppSpecification"
    ]
    """<p>Configures the model explainability job to run a specified Docker container image.</p>"""
    model_explainability_job_input: NotRequired[
        "capo_sagemaker.types.model_explainability_job_input.ModelExplainabilityJobInput"
    ]
    """<p>Inputs for the model explainability job.</p>"""
    model_explainability_job_output_config: NotRequired[
        "capo_sagemaker.types.monitoring_output_config.MonitoringOutputConfig"
    ]
    job_resources: NotRequired[
        "capo_sagemaker.types.monitoring_resources.MonitoringResources"
    ]
    network_config: NotRequired[
        "capo_sagemaker.types.monitoring_network_config.MonitoringNetworkConfig"
    ]
    """<p>Networking options for a model explainability job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that has read permission to the input data location and write permission to the output data location in Amazon S3.</p>"""
    stopping_condition: NotRequired[
        "capo_sagemaker.types.monitoring_stopping_condition.MonitoringStoppingCondition"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeModelExplainabilityJobDefinitionResponse:
    out: DescribeModelExplainabilityJobDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobDefinitionArn") is not None:
        out["job_definition_arn"] = data["JobDefinitionArn"]
    if data.get("JobDefinitionName") is not None:
        out["job_definition_name"] = data["JobDefinitionName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("ModelExplainabilityBaselineConfig") is not None:
        import capo_sagemaker.types.model_explainability_baseline_config

        out["model_explainability_baseline_config"] = (
            capo_sagemaker.types.model_explainability_baseline_config._deserialize_aws_json_1_1(
                data["ModelExplainabilityBaselineConfig"]
            )
        )
    if data.get("ModelExplainabilityAppSpecification") is not None:
        import capo_sagemaker.types.model_explainability_app_specification

        out["model_explainability_app_specification"] = (
            capo_sagemaker.types.model_explainability_app_specification._deserialize_aws_json_1_1(
                data["ModelExplainabilityAppSpecification"]
            )
        )
    if data.get("ModelExplainabilityJobInput") is not None:
        import capo_sagemaker.types.model_explainability_job_input

        out["model_explainability_job_input"] = (
            capo_sagemaker.types.model_explainability_job_input._deserialize_aws_json_1_1(
                data["ModelExplainabilityJobInput"]
            )
        )
    if data.get("ModelExplainabilityJobOutputConfig") is not None:
        import capo_sagemaker.types.monitoring_output_config

        out["model_explainability_job_output_config"] = (
            capo_sagemaker.types.monitoring_output_config._deserialize_aws_json_1_1(
                data["ModelExplainabilityJobOutputConfig"]
            )
        )
    if data.get("JobResources") is not None:
        import capo_sagemaker.types.monitoring_resources

        out["job_resources"] = (
            capo_sagemaker.types.monitoring_resources._deserialize_aws_json_1_1(
                data["JobResources"]
            )
        )
    if data.get("NetworkConfig") is not None:
        import capo_sagemaker.types.monitoring_network_config

        out["network_config"] = (
            capo_sagemaker.types.monitoring_network_config._deserialize_aws_json_1_1(
                data["NetworkConfig"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("StoppingCondition") is not None:
        import capo_sagemaker.types.monitoring_stopping_condition

        out["stopping_condition"] = (
            capo_sagemaker.types.monitoring_stopping_condition._deserialize_aws_json_1_1(
                data["StoppingCondition"]
            )
        )
    return out
