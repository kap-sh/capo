"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InvocationResultMember``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.api_result
    import capo_bedrock_agent_runtime.types.function_result


class InvocationResultMemberApiResultMember(TypedDict, closed=True):
    apiResult: "capo_bedrock_agent_runtime.types.api_result.ApiResult"


class InvocationResultMemberFunctionResultMember(TypedDict, closed=True):
    functionResult: "capo_bedrock_agent_runtime.types.function_result.FunctionResult"


InvocationResultMember: TypeAlias = (
    InvocationResultMemberApiResultMember
    | InvocationResultMemberFunctionResultMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: InvocationResultMember) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InvocationResultMember: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "apiResult" in value:
        import capo_bedrock_agent_runtime.types.api_result

        return {
            "apiResult": capo_bedrock_agent_runtime.types.api_result._serialize_json(
                value["apiResult"]
            )
        }
    elif "functionResult" in value:
        import capo_bedrock_agent_runtime.types.function_result

        return {
            "functionResult": capo_bedrock_agent_runtime.types.function_result._serialize_json(
                value["functionResult"]
            )
        }
    else:
        raise SerializationError("InvocationResultMember: no variant present")


def _deserialize_json(data: dict) -> InvocationResultMember:
    if data.get("apiResult") is not None:
        import capo_bedrock_agent_runtime.types.api_result

        return {
            "apiResult": capo_bedrock_agent_runtime.types.api_result._deserialize_json(
                data["apiResult"]
            )
        }
    elif data.get("functionResult") is not None:
        import capo_bedrock_agent_runtime.types.function_result

        return {
            "functionResult": capo_bedrock_agent_runtime.types.function_result._deserialize_json(
                data["functionResult"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("InvocationResultMember: no recognized variant key")


def _redact_sensitive(value: InvocationResultMember) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "apiResult" in value:
        import capo_bedrock_agent_runtime.types.api_result

        out["apiResult"] = (
            capo_bedrock_agent_runtime.types.api_result._redact_sensitive(
                value["apiResult"]
            )
        )
    return out
