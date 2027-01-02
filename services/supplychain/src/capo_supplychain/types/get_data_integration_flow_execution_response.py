"""Generated from Smithy shape ``com.amazonaws.supplychain#GetDataIntegrationFlowExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_execution


class GetDataIntegrationFlowExecutionResponse(TypedDict, closed=True):
    flow_execution: "capo_supplychain.types.data_integration_flow_execution.DataIntegrationFlowExecution"
    """<p>The flow execution details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataIntegrationFlowExecutionResponse:
    out: GetDataIntegrationFlowExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowExecution") is not None:
        import capo_supplychain.types.data_integration_flow_execution

        out["flow_execution"] = (
            capo_supplychain.types.data_integration_flow_execution._deserialize_json(
                data["flowExecution"]
            )
        )
    else:
        raise DeserializationError(
            "GetDataIntegrationFlowExecutionResponse.flow_execution required"
        )
    return out
