"""Generated from Smithy shape ``com.amazonaws.sagemaker#FlowDefinitionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.flow_definition_arn
    import capo_sagemaker.types.flow_definition_name
    import capo_sagemaker.types.flow_definition_status
    import capo_sagemaker.types.timestamp


class FlowDefinitionSummary(TypedDict, closed=True):
    flow_definition_name: NotRequired[
        "capo_sagemaker.types.flow_definition_name.FlowDefinitionName"
    ]
    """<p>The name of the flow definition.</p>"""
    flow_definition_arn: NotRequired[
        "capo_sagemaker.types.flow_definition_arn.FlowDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the flow definition.</p>"""
    flow_definition_status: NotRequired[
        "capo_sagemaker.types.flow_definition_status.FlowDefinitionStatus"
    ]
    """<p>The status of the flow definition. Valid values:</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when SageMaker created the flow definition.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The reason why the flow definition creation failed. A failure reason is returned only when the flow definition status is <code>Failed</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlowDefinitionSummary:
    out: FlowDefinitionSummary = {}  # type: ignore[typeddict-item]
    if data.get("FlowDefinitionName") is not None:
        out["flow_definition_name"] = data["FlowDefinitionName"]
    if data.get("FlowDefinitionArn") is not None:
        out["flow_definition_arn"] = data["FlowDefinitionArn"]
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
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
