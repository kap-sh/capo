"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FunctionSchema``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.functions


class FunctionSchemaFunctionsMember(TypedDict, closed=True):
    functions: "capo_bedrock_agent_runtime.types.functions.Functions"


FunctionSchema: TypeAlias = FunctionSchemaFunctionsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionSchema) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FunctionSchema: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "functions" in value:
        import capo_bedrock_agent_runtime.types.functions

        return {
            "functions": capo_bedrock_agent_runtime.types.functions._serialize_json(
                value["functions"]
            )
        }
    else:
        raise SerializationError("FunctionSchema: no variant present")


def _redact_sensitive(value: FunctionSchema) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "functions" in value:
        import capo_bedrock_agent_runtime.types.functions

        out["functions"] = capo_bedrock_agent_runtime.types.functions._redact_sensitive(
            value["functions"]
        )
    return out
