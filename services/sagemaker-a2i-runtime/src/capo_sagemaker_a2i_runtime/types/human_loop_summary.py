"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#HumanLoopSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.failure_reason
    import capo_sagemaker_a2i_runtime.types.flow_definition_arn
    import capo_sagemaker_a2i_runtime.types.human_loop_name
    import capo_sagemaker_a2i_runtime.types.human_loop_status
    import capo_sagemaker_a2i_runtime.types.timestamp


class HumanLoopSummary(TypedDict, closed=True):
    human_loop_name: NotRequired[
        "capo_sagemaker_a2i_runtime.types.human_loop_name.HumanLoopName"
    ]
    """<p>The name of the human loop.</p>"""
    human_loop_status: NotRequired[
        "capo_sagemaker_a2i_runtime.types.human_loop_status.HumanLoopStatus"
    ]
    """<p>The status of the human loop. </p>"""
    creation_time: NotRequired["capo_sagemaker_a2i_runtime.types.timestamp.Timestamp"]
    """<p>When Amazon Augmented AI created the human loop.</p>"""
    failure_reason: NotRequired[
        "capo_sagemaker_a2i_runtime.types.failure_reason.FailureReason"
    ]
    """<p>The reason why the human loop failed. A failure reason is returned when the status of the human loop is <code>Failed</code>.</p>"""
    flow_definition_arn: NotRequired[
        "capo_sagemaker_a2i_runtime.types.flow_definition_arn.FlowDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the flow definition used to configure the human loop.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HumanLoopSummary:
    out: HumanLoopSummary = {}  # type: ignore[typeddict-item]
    if data.get("HumanLoopName") is not None:
        out["human_loop_name"] = data["HumanLoopName"]
    if data.get("HumanLoopStatus") is not None:
        import capo_sagemaker_a2i_runtime.types.human_loop_status

        out["human_loop_status"] = (
            capo_sagemaker_a2i_runtime.types.human_loop_status._deserialize_json(
                data["HumanLoopStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker_a2i_runtime.types.timestamp

        out["creation_time"] = (
            capo_sagemaker_a2i_runtime.types.timestamp._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("FlowDefinitionArn") is not None:
        out["flow_definition_arn"] = data["FlowDefinitionArn"]
    return out
