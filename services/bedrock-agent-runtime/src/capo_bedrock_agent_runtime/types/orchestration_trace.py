"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#OrchestrationTrace``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.invocation_input
    import capo_bedrock_agent_runtime.types.model_invocation_input
    import capo_bedrock_agent_runtime.types.observation
    import capo_bedrock_agent_runtime.types.orchestration_model_invocation_output
    import capo_bedrock_agent_runtime.types.rationale


class OrchestrationTraceRationaleMember(TypedDict, closed=True):
    rationale: "capo_bedrock_agent_runtime.types.rationale.Rationale"


class OrchestrationTraceInvocationInputMember(TypedDict, closed=True):
    invocationInput: "capo_bedrock_agent_runtime.types.invocation_input.InvocationInput"


class OrchestrationTraceObservationMember(TypedDict, closed=True):
    observation: "capo_bedrock_agent_runtime.types.observation.Observation"


class OrchestrationTraceModelInvocationInputMember(TypedDict, closed=True):
    modelInvocationInput: (
        "capo_bedrock_agent_runtime.types.model_invocation_input.ModelInvocationInput"
    )


class OrchestrationTraceModelInvocationOutputMember(TypedDict, closed=True):
    modelInvocationOutput: "capo_bedrock_agent_runtime.types.orchestration_model_invocation_output.OrchestrationModelInvocationOutput"


OrchestrationTrace: TypeAlias = (
    OrchestrationTraceRationaleMember
    | OrchestrationTraceInvocationInputMember
    | OrchestrationTraceObservationMember
    | OrchestrationTraceModelInvocationInputMember
    | OrchestrationTraceModelInvocationOutputMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrchestrationTrace:
    if data.get("rationale") is not None:
        import capo_bedrock_agent_runtime.types.rationale

        return {
            "rationale": capo_bedrock_agent_runtime.types.rationale._deserialize_json(
                data["rationale"]
            )
        }
    elif data.get("invocationInput") is not None:
        import capo_bedrock_agent_runtime.types.invocation_input

        return {
            "invocationInput": capo_bedrock_agent_runtime.types.invocation_input._deserialize_json(
                data["invocationInput"]
            )
        }
    elif data.get("observation") is not None:
        import capo_bedrock_agent_runtime.types.observation

        return {
            "observation": capo_bedrock_agent_runtime.types.observation._deserialize_json(
                data["observation"]
            )
        }
    elif data.get("modelInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.model_invocation_input

        return {
            "modelInvocationInput": capo_bedrock_agent_runtime.types.model_invocation_input._deserialize_json(
                data["modelInvocationInput"]
            )
        }
    elif data.get("modelInvocationOutput") is not None:
        import capo_bedrock_agent_runtime.types.orchestration_model_invocation_output

        return {
            "modelInvocationOutput": capo_bedrock_agent_runtime.types.orchestration_model_invocation_output._deserialize_json(
                data["modelInvocationOutput"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("OrchestrationTrace: no recognized variant key")
