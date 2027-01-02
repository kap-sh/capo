"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeModelOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.container_definition
    import capo_sagemaker.types.container_definition_list
    import capo_sagemaker.types.deployment_recommendation
    import capo_sagemaker.types.inference_execution_config
    import capo_sagemaker.types.model_arn
    import capo_sagemaker.types.model_name
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.vpc_config


class DescribeModelOutput(TypedDict, closed=True):
    model_name: NotRequired["capo_sagemaker.types.model_name.ModelName"]
    """<p>Name of the SageMaker model.</p>"""
    primary_container: NotRequired[
        "capo_sagemaker.types.container_definition.ContainerDefinition"
    ]
    """<p>The location of the primary inference code, associated artifacts, and custom environment map that the inference code uses when it is deployed in production. </p>"""
    containers: NotRequired[
        "capo_sagemaker.types.container_definition_list.ContainerDefinitionList"
    ]
    """<p>The containers in the inference pipeline.</p>"""
    inference_execution_config: NotRequired[
        "capo_sagemaker.types.inference_execution_config.InferenceExecutionConfig"
    ]
    """<p>Specifies details of how containers in a multi-container endpoint are called.</p>"""
    execution_role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that you specified for the model.</p>"""
    vpc_config: NotRequired["capo_sagemaker.types.vpc_config.VpcConfig"]
    """<p>A <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html">VpcConfig</a> object that specifies the VPC that this model has access to. For more information, see <a href="https://docs.aws.amazon.com/sagemaker/latest/dg/host-vpc.html">Protect Endpoints by Using an Amazon Virtual Private Cloud</a> </p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that shows when the model was created.</p>"""
    model_arn: NotRequired["capo_sagemaker.types.model_arn.ModelArn"]
    """<p>The Amazon Resource Name (ARN) of the model.</p>"""
    enable_network_isolation: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>If <code>True</code>, no inbound or outbound network calls can be made to or from the model container.</p>"""
    deployment_recommendation: NotRequired[
        "capo_sagemaker.types.deployment_recommendation.DeploymentRecommendation"
    ]
    """<p>A set of recommended deployment configurations for the model.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeModelOutput:
    out: DescribeModelOutput = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("PrimaryContainer") is not None:
        import capo_sagemaker.types.container_definition

        out["primary_container"] = (
            capo_sagemaker.types.container_definition._deserialize_aws_json_1_1(
                data["PrimaryContainer"]
            )
        )
    if data.get("Containers") is not None:
        import capo_sagemaker.types.container_definition_list

        out["containers"] = (
            capo_sagemaker.types.container_definition_list._deserialize_aws_json_1_1(
                data["Containers"]
            )
        )
    if data.get("InferenceExecutionConfig") is not None:
        import capo_sagemaker.types.inference_execution_config

        out["inference_execution_config"] = (
            capo_sagemaker.types.inference_execution_config._deserialize_aws_json_1_1(
                data["InferenceExecutionConfig"]
            )
        )
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("VpcConfig") is not None:
        import capo_sagemaker.types.vpc_config

        out["vpc_config"] = capo_sagemaker.types.vpc_config._deserialize_aws_json_1_1(
            data["VpcConfig"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("EnableNetworkIsolation") is not None:
        out["enable_network_isolation"] = data["EnableNetworkIsolation"]
    if data.get("DeploymentRecommendation") is not None:
        import capo_sagemaker.types.deployment_recommendation

        out["deployment_recommendation"] = (
            capo_sagemaker.types.deployment_recommendation._deserialize_aws_json_1_1(
                data["DeploymentRecommendation"]
            )
        )
    return out
