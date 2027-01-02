"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InvocationInputMember``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.api_invocation_input
    import capo_bedrock_agent_runtime.types.function_invocation_input


class InvocationInputMemberApiInvocationInputMember(TypedDict, closed=True):
    apiInvocationInput: (
        "capo_bedrock_agent_runtime.types.api_invocation_input.ApiInvocationInput"
    )


class InvocationInputMemberFunctionInvocationInputMember(TypedDict, closed=True):
    functionInvocationInput: "capo_bedrock_agent_runtime.types.function_invocation_input.FunctionInvocationInput"


InvocationInputMember: TypeAlias = (
    InvocationInputMemberApiInvocationInputMember
    | InvocationInputMemberFunctionInvocationInputMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvocationInputMember:
    if data.get("apiInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.api_invocation_input

        return {
            "apiInvocationInput": capo_bedrock_agent_runtime.types.api_invocation_input._deserialize_json(
                data["apiInvocationInput"]
            )
        }
    elif data.get("functionInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.function_invocation_input

        return {
            "functionInvocationInput": capo_bedrock_agent_runtime.types.function_invocation_input._deserialize_json(
                data["functionInvocationInput"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("InvocationInputMember: no recognized variant key")


def _redact_sensitive(value: InvocationInputMember) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "apiInvocationInput" in value:
        import capo_bedrock_agent_runtime.types.api_invocation_input

        out["apiInvocationInput"] = (
            capo_bedrock_agent_runtime.types.api_invocation_input._redact_sensitive(
                value["apiInvocationInput"]
            )
        )
    if "functionInvocationInput" in value:
        import capo_bedrock_agent_runtime.types.function_invocation_input

        out["functionInvocationInput"] = (
            capo_bedrock_agent_runtime.types.function_invocation_input._redact_sensitive(
                value["functionInvocationInput"]
            )
        )
    return out
