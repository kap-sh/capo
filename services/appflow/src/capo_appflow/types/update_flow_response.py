"""Generated from Smithy shape ``com.amazonaws.appflow#UpdateFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.flow_status


class UpdateFlowResponse(TypedDict, closed=True):
    flow_status: NotRequired["capo_appflow.types.flow_status.FlowStatus"]
    """<p>Indicates the current status of the flow. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateFlowResponse:
    out: UpdateFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowStatus") is not None:
        import capo_appflow.types.flow_status

        out["flow_status"] = capo_appflow.types.flow_status._deserialize_json(
            data["flowStatus"]
        )
    return out
