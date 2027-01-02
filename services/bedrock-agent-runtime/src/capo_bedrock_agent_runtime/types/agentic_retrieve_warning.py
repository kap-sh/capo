"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveWarning``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_guardrail_warning
    import capo_bedrock_agent_runtime.types.agentic_retrieve_warning_message


class AgenticRetrieveWarningMessageMember(TypedDict, closed=True):
    message: "capo_bedrock_agent_runtime.types.agentic_retrieve_warning_message.AgenticRetrieveWarningMessage"


class AgenticRetrieveWarningGuardrailMember(TypedDict, closed=True):
    guardrail: "capo_bedrock_agent_runtime.types.agentic_retrieve_guardrail_warning.AgenticRetrieveGuardrailWarning"


AgenticRetrieveWarning: TypeAlias = (
    AgenticRetrieveWarningMessageMember
    | AgenticRetrieveWarningGuardrailMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgenticRetrieveWarning:
    if data.get("message") is not None:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_warning_message

        return {
            "message": capo_bedrock_agent_runtime.types.agentic_retrieve_warning_message._deserialize_json(
                data["message"]
            )
        }
    elif data.get("guardrail") is not None:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_guardrail_warning

        return {
            "guardrail": capo_bedrock_agent_runtime.types.agentic_retrieve_guardrail_warning._deserialize_json(
                data["guardrail"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AgenticRetrieveWarning: no recognized variant key")
