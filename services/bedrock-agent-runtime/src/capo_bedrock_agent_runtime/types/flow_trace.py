"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowTrace``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_trace_condition_node_result_event
    import capo_bedrock_agent_runtime.types.flow_trace_dependency_event
    import capo_bedrock_agent_runtime.types.flow_trace_node_action_event
    import capo_bedrock_agent_runtime.types.flow_trace_node_input_event
    import capo_bedrock_agent_runtime.types.flow_trace_node_output_event


class FlowTraceNodeInputTraceMember(TypedDict, closed=True):
    nodeInputTrace: "capo_bedrock_agent_runtime.types.flow_trace_node_input_event.FlowTraceNodeInputEvent"


class FlowTraceNodeOutputTraceMember(TypedDict, closed=True):
    nodeOutputTrace: "capo_bedrock_agent_runtime.types.flow_trace_node_output_event.FlowTraceNodeOutputEvent"


class FlowTraceConditionNodeResultTraceMember(TypedDict, closed=True):
    conditionNodeResultTrace: "capo_bedrock_agent_runtime.types.flow_trace_condition_node_result_event.FlowTraceConditionNodeResultEvent"


class FlowTraceNodeActionTraceMember(TypedDict, closed=True):
    nodeActionTrace: "capo_bedrock_agent_runtime.types.flow_trace_node_action_event.FlowTraceNodeActionEvent"


class FlowTraceNodeDependencyTraceMember(TypedDict, closed=True):
    nodeDependencyTrace: "capo_bedrock_agent_runtime.types.flow_trace_dependency_event.FlowTraceDependencyEvent"


FlowTrace: TypeAlias = (
    FlowTraceNodeInputTraceMember
    | FlowTraceNodeOutputTraceMember
    | FlowTraceConditionNodeResultTraceMember
    | FlowTraceNodeActionTraceMember
    | FlowTraceNodeDependencyTraceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowTrace:
    if data.get("nodeInputTrace") is not None:
        import capo_bedrock_agent_runtime.types.flow_trace_node_input_event

        return {
            "nodeInputTrace": capo_bedrock_agent_runtime.types.flow_trace_node_input_event._deserialize_json(
                data["nodeInputTrace"]
            )
        }
    elif data.get("nodeOutputTrace") is not None:
        import capo_bedrock_agent_runtime.types.flow_trace_node_output_event

        return {
            "nodeOutputTrace": capo_bedrock_agent_runtime.types.flow_trace_node_output_event._deserialize_json(
                data["nodeOutputTrace"]
            )
        }
    elif data.get("conditionNodeResultTrace") is not None:
        import capo_bedrock_agent_runtime.types.flow_trace_condition_node_result_event

        return {
            "conditionNodeResultTrace": capo_bedrock_agent_runtime.types.flow_trace_condition_node_result_event._deserialize_json(
                data["conditionNodeResultTrace"]
            )
        }
    elif data.get("nodeActionTrace") is not None:
        import capo_bedrock_agent_runtime.types.flow_trace_node_action_event

        return {
            "nodeActionTrace": capo_bedrock_agent_runtime.types.flow_trace_node_action_event._deserialize_json(
                data["nodeActionTrace"]
            )
        }
    elif data.get("nodeDependencyTrace") is not None:
        import capo_bedrock_agent_runtime.types.flow_trace_dependency_event

        return {
            "nodeDependencyTrace": capo_bedrock_agent_runtime.types.flow_trace_dependency_event._deserialize_json(
                data["nodeDependencyTrace"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FlowTrace: no recognized variant key")
