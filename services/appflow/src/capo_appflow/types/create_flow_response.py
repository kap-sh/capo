"""Generated from Smithy shape ``com.amazonaws.appflow#CreateFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.flow_arn
    import capo_appflow.types.flow_status


class CreateFlowResponse(TypedDict, closed=True):
    flow_arn: NotRequired["capo_appflow.types.flow_arn.FlowArn"]
    """<p> The flow's Amazon Resource Name (ARN). </p>"""
    flow_status: NotRequired["capo_appflow.types.flow_status.FlowStatus"]
    """<p> Indicates the current status of the flow. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFlowResponse:
    out: CreateFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("flowStatus") is not None:
        import capo_appflow.types.flow_status

        out["flow_status"] = capo_appflow.types.flow_status._deserialize_json(
            data["flowStatus"]
        )
    return out
