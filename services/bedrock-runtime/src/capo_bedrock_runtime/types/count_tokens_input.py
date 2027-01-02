"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CountTokensInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.converse_tokens_request
    import capo_bedrock_runtime.types.invoke_model_tokens_request


class CountTokensInputInvokeModelMember(TypedDict, closed=True):
    invokeModel: "capo_bedrock_runtime.types.invoke_model_tokens_request.InvokeModelTokensRequest"


class CountTokensInputConverseMember(TypedDict, closed=True):
    converse: "capo_bedrock_runtime.types.converse_tokens_request.ConverseTokensRequest"


CountTokensInput: TypeAlias = (
    CountTokensInputInvokeModelMember
    | CountTokensInputConverseMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CountTokensInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CountTokensInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "invokeModel" in value:
        import capo_bedrock_runtime.types.invoke_model_tokens_request

        return {
            "invokeModel": capo_bedrock_runtime.types.invoke_model_tokens_request._serialize_json(
                value["invokeModel"]
            )
        }
    elif "converse" in value:
        import capo_bedrock_runtime.types.converse_tokens_request

        return {
            "converse": capo_bedrock_runtime.types.converse_tokens_request._serialize_json(
                value["converse"]
            )
        }
    else:
        raise SerializationError("CountTokensInput: no variant present")


def _redact_sensitive(value: CountTokensInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "invokeModel" in value:
        import capo_bedrock_runtime.types.invoke_model_tokens_request

        out["invokeModel"] = (
            capo_bedrock_runtime.types.invoke_model_tokens_request._redact_sensitive(
                value["invokeModel"]
            )
        )
    if "converse" in value:
        import capo_bedrock_runtime.types.converse_tokens_request

        out["converse"] = (
            capo_bedrock_runtime.types.converse_tokens_request._redact_sensitive(
                value["converse"]
            )
        )
    return out
