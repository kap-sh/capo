"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#PostProcessingTrace``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.model_invocation_input
    import capo_bedrock_agent_runtime.types.post_processing_model_invocation_output


class PostProcessingTraceModelInvocationInputMember(TypedDict, closed=True):
    modelInvocationInput: (
        "capo_bedrock_agent_runtime.types.model_invocation_input.ModelInvocationInput"
    )


class PostProcessingTraceModelInvocationOutputMember(TypedDict, closed=True):
    modelInvocationOutput: "capo_bedrock_agent_runtime.types.post_processing_model_invocation_output.PostProcessingModelInvocationOutput"


PostProcessingTrace: TypeAlias = (
    PostProcessingTraceModelInvocationInputMember
    | PostProcessingTraceModelInvocationOutputMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PostProcessingTrace:
    if data.get("modelInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.model_invocation_input

        return {
            "modelInvocationInput": capo_bedrock_agent_runtime.types.model_invocation_input._deserialize_json(
                data["modelInvocationInput"]
            )
        }
    elif data.get("modelInvocationOutput") is not None:
        import capo_bedrock_agent_runtime.types.post_processing_model_invocation_output

        return {
            "modelInvocationOutput": capo_bedrock_agent_runtime.types.post_processing_model_invocation_output._deserialize_json(
                data["modelInvocationOutput"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PostProcessingTrace: no recognized variant key")
