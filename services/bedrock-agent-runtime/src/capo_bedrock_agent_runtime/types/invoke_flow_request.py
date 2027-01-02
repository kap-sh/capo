"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InvokeFlowRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_alias_identifier
    import capo_bedrock_agent_runtime.types.flow_execution_id
    import capo_bedrock_agent_runtime.types.flow_identifier
    import capo_bedrock_agent_runtime.types.flow_inputs
    import capo_bedrock_agent_runtime.types.model_performance_configuration


class InvokeFlowRequest(TypedDict, closed=True):
    flow_identifier: "capo_bedrock_agent_runtime.types.flow_identifier.FlowIdentifier"
    """<p>The unique identifier of the flow.</p>"""
    flow_alias_identifier: (
        "capo_bedrock_agent_runtime.types.flow_alias_identifier.FlowAliasIdentifier"
    )
    """<p>The unique identifier of the flow alias.</p>"""
    inputs: "capo_bedrock_agent_runtime.types.flow_inputs.FlowInputs"
    """<p>A list of objects, each containing information about an input into the flow.</p>"""
    enable_trace: NotRequired["bool"]
    """<p>Specifies whether to return the trace for the flow or not. Traces track inputs and outputs for nodes in the flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html">Track each step in your prompt flow by viewing its trace in Amazon Bedrock</a>.</p>"""
    model_performance_configuration: NotRequired[
        "capo_bedrock_agent_runtime.types.model_performance_configuration.ModelPerformanceConfiguration"
    ]
    """<p>Model performance settings for the request.</p>"""
    execution_id: NotRequired[
        "capo_bedrock_agent_runtime.types.flow_execution_id.FlowExecutionId"
    ]
    """<p>The unique identifier for the current flow execution. If you don't provide a value, Amazon Bedrock creates the identifier for you. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InvokeFlowRequest) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.flow_inputs

    out["inputs"] = capo_bedrock_agent_runtime.types.flow_inputs._serialize_json(
        value["inputs"]
    )
    if "enable_trace" in value:
        out["enableTrace"] = value["enable_trace"]
    if "model_performance_configuration" in value:
        import capo_bedrock_agent_runtime.types.model_performance_configuration

        out["modelPerformanceConfiguration"] = (
            capo_bedrock_agent_runtime.types.model_performance_configuration._serialize_json(
                value["model_performance_configuration"]
            )
        )
    if "execution_id" in value:
        out["executionId"] = value["execution_id"]
    return out


def _redact_sensitive(value: InvokeFlowRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "inputs" in value:
        import capo_bedrock_agent_runtime.types.flow_inputs

        out["inputs"] = capo_bedrock_agent_runtime.types.flow_inputs._redact_sensitive(
            value["inputs"]
        )
    return out
