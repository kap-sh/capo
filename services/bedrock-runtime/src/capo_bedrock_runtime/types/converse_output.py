"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ConverseOutput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.message


class ConverseOutputMessageMember(TypedDict, closed=True):
    message: "capo_bedrock_runtime.types.message.Message"


ConverseOutput: TypeAlias = ConverseOutputMessageMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConverseOutput:
    if data.get("message") is not None:
        import capo_bedrock_runtime.types.message

        return {
            "message": capo_bedrock_runtime.types.message._deserialize_json(
                data["message"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ConverseOutput: no recognized variant key")


def _redact_sensitive(value: ConverseOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        import capo_bedrock_runtime.types.message

        out["message"] = capo_bedrock_runtime.types.message._redact_sensitive(
            value["message"]
        )
    return out
