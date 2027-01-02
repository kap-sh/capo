"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#Trace``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.custom_orchestration_trace
    import capo_bedrock_agent_runtime.types.failure_trace
    import capo_bedrock_agent_runtime.types.guardrail_trace
    import capo_bedrock_agent_runtime.types.orchestration_trace
    import capo_bedrock_agent_runtime.types.post_processing_trace
    import capo_bedrock_agent_runtime.types.pre_processing_trace
    import capo_bedrock_agent_runtime.types.routing_classifier_trace


class TraceGuardrailTraceMember(TypedDict, closed=True):
    guardrailTrace: "capo_bedrock_agent_runtime.types.guardrail_trace.GuardrailTrace"


class TracePreProcessingTraceMember(TypedDict, closed=True):
    preProcessingTrace: (
        "capo_bedrock_agent_runtime.types.pre_processing_trace.PreProcessingTrace"
    )


class TraceOrchestrationTraceMember(TypedDict, closed=True):
    orchestrationTrace: (
        "capo_bedrock_agent_runtime.types.orchestration_trace.OrchestrationTrace"
    )


class TracePostProcessingTraceMember(TypedDict, closed=True):
    postProcessingTrace: (
        "capo_bedrock_agent_runtime.types.post_processing_trace.PostProcessingTrace"
    )


class TraceRoutingClassifierTraceMember(TypedDict, closed=True):
    routingClassifierTrace: "capo_bedrock_agent_runtime.types.routing_classifier_trace.RoutingClassifierTrace"


class TraceFailureTraceMember(TypedDict, closed=True):
    failureTrace: "capo_bedrock_agent_runtime.types.failure_trace.FailureTrace"


class TraceCustomOrchestrationTraceMember(TypedDict, closed=True):
    customOrchestrationTrace: "capo_bedrock_agent_runtime.types.custom_orchestration_trace.CustomOrchestrationTrace"


Trace: TypeAlias = (
    TraceGuardrailTraceMember
    | TracePreProcessingTraceMember
    | TraceOrchestrationTraceMember
    | TracePostProcessingTraceMember
    | TraceRoutingClassifierTraceMember
    | TraceFailureTraceMember
    | TraceCustomOrchestrationTraceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Trace:
    if data.get("guardrailTrace") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_trace

        return {
            "guardrailTrace": capo_bedrock_agent_runtime.types.guardrail_trace._deserialize_json(
                data["guardrailTrace"]
            )
        }
    elif data.get("preProcessingTrace") is not None:
        import capo_bedrock_agent_runtime.types.pre_processing_trace

        return {
            "preProcessingTrace": capo_bedrock_agent_runtime.types.pre_processing_trace._deserialize_json(
                data["preProcessingTrace"]
            )
        }
    elif data.get("orchestrationTrace") is not None:
        import capo_bedrock_agent_runtime.types.orchestration_trace

        return {
            "orchestrationTrace": capo_bedrock_agent_runtime.types.orchestration_trace._deserialize_json(
                data["orchestrationTrace"]
            )
        }
    elif data.get("postProcessingTrace") is not None:
        import capo_bedrock_agent_runtime.types.post_processing_trace

        return {
            "postProcessingTrace": capo_bedrock_agent_runtime.types.post_processing_trace._deserialize_json(
                data["postProcessingTrace"]
            )
        }
    elif data.get("routingClassifierTrace") is not None:
        import capo_bedrock_agent_runtime.types.routing_classifier_trace

        return {
            "routingClassifierTrace": capo_bedrock_agent_runtime.types.routing_classifier_trace._deserialize_json(
                data["routingClassifierTrace"]
            )
        }
    elif data.get("failureTrace") is not None:
        import capo_bedrock_agent_runtime.types.failure_trace

        return {
            "failureTrace": capo_bedrock_agent_runtime.types.failure_trace._deserialize_json(
                data["failureTrace"]
            )
        }
    elif data.get("customOrchestrationTrace") is not None:
        import capo_bedrock_agent_runtime.types.custom_orchestration_trace

        return {
            "customOrchestrationTrace": capo_bedrock_agent_runtime.types.custom_orchestration_trace._deserialize_json(
                data["customOrchestrationTrace"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Trace: no recognized variant key")
