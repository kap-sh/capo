"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeFlowDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.flow_definition_arn
    import capo_sagemaker.types.flow_definition_name
    import capo_sagemaker.types.flow_definition_output_config
    import capo_sagemaker.types.flow_definition_status
    import capo_sagemaker.types.human_loop_activation_config
    import capo_sagemaker.types.human_loop_config
    import capo_sagemaker.types.human_loop_request_source
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class DescribeFlowDefinitionResponse(TypedDict, closed=True):
    flow_definition_arn: NotRequired[
        "capo_sagemaker.types.flow_definition_arn.FlowDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the flow defintion.</p>"""
    flow_definition_name: NotRequired[
        "capo_sagemaker.types.flow_definition_name.FlowDefinitionName"
    ]
    """<p>The Amazon Resource Name (ARN) of the flow definition.</p>"""
    flow_definition_status: NotRequired[
        "capo_sagemaker.types.flow_definition_status.FlowDefinitionStatus"
    ]
    """<p>The status of the flow definition. Valid values are listed below.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when the flow definition was created.</p>"""
    human_loop_request_source: NotRequired[
        "capo_sagemaker.types.human_loop_request_source.HumanLoopRequestSource"
    ]
    """<p>Container for configuring the source of human task requests. Used to specify if Amazon Rekognition or Amazon Textract is used as an integration source.</p>"""
    human_loop_activation_config: NotRequired[
        "capo_sagemaker.types.human_loop_activation_config.HumanLoopActivationConfig"
    ]
    """<p>An object containing information about what triggers a human review workflow.</p>"""
    human_loop_config: NotRequired[
        "capo_sagemaker.types.human_loop_config.HumanLoopConfig"
    ]
    """<p>An object containing information about who works on the task, the workforce task price, and other task details.</p>"""
    output_config: NotRequired[
        "capo_sagemaker.types.flow_definition_output_config.FlowDefinitionOutputConfig"
    ]
    """<p>An object containing information about the output file.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) execution role for the flow definition.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The reason your flow definition failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFlowDefinitionResponse:
    out: DescribeFlowDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlowDefinitionArn") is not None:
        out["flow_definition_arn"] = data["FlowDefinitionArn"]
    if data.get("FlowDefinitionName") is not None:
        out["flow_definition_name"] = data["FlowDefinitionName"]
    if data.get("FlowDefinitionStatus") is not None:
        import capo_sagemaker.types.flow_definition_status

        out["flow_definition_status"] = (
            capo_sagemaker.types.flow_definition_status._deserialize_aws_json_1_1(
                data["FlowDefinitionStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("HumanLoopRequestSource") is not None:
        import capo_sagemaker.types.human_loop_request_source

        out["human_loop_request_source"] = (
            capo_sagemaker.types.human_loop_request_source._deserialize_aws_json_1_1(
                data["HumanLoopRequestSource"]
            )
        )
    if data.get("HumanLoopActivationConfig") is not None:
        import capo_sagemaker.types.human_loop_activation_config

        out["human_loop_activation_config"] = (
            capo_sagemaker.types.human_loop_activation_config._deserialize_aws_json_1_1(
                data["HumanLoopActivationConfig"]
            )
        )
    if data.get("HumanLoopConfig") is not None:
        import capo_sagemaker.types.human_loop_config

        out["human_loop_config"] = (
            capo_sagemaker.types.human_loop_config._deserialize_aws_json_1_1(
                data["HumanLoopConfig"]
            )
        )
    if data.get("OutputConfig") is not None:
        import capo_sagemaker.types.flow_definition_output_config

        out["output_config"] = (
            capo_sagemaker.types.flow_definition_output_config._deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
