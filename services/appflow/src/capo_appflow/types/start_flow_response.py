"""Generated from Smithy shape ``com.amazonaws.appflow#StartFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.execution_id
    import capo_appflow.types.flow_arn
    import capo_appflow.types.flow_status


class StartFlowResponse(TypedDict, closed=True):
    flow_arn: NotRequired["capo_appflow.types.flow_arn.FlowArn"]
    """<p> The flow's Amazon Resource Name (ARN). </p>"""
    flow_status: NotRequired["capo_appflow.types.flow_status.FlowStatus"]
    """<p> Indicates the current status of the flow. </p>"""
    execution_id: NotRequired["capo_appflow.types.execution_id.ExecutionId"]
    """<p> Returns the internal execution ID of an on-demand flow when the flow is started. For scheduled or event-triggered flows, this value is null. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartFlowResponse:
    out: StartFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("flowStatus") is not None:
        import capo_appflow.types.flow_status

        out["flow_status"] = capo_appflow.types.flow_status._deserialize_json(
            data["flowStatus"]
        )
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    return out
