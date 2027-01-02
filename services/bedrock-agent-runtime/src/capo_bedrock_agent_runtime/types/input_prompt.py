"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InputPrompt``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.text_prompt


class InputPromptTextPromptMember(TypedDict, closed=True):
    textPrompt: "capo_bedrock_agent_runtime.types.text_prompt.TextPrompt"


InputPrompt: TypeAlias = InputPromptTextPromptMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: InputPrompt) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InputPrompt: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "textPrompt" in value:
        import capo_bedrock_agent_runtime.types.text_prompt

        return {
            "textPrompt": capo_bedrock_agent_runtime.types.text_prompt._serialize_json(
                value["textPrompt"]
            )
        }
    else:
        raise SerializationError("InputPrompt: no variant present")


def _redact_sensitive(value: InputPrompt) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "textPrompt" in value:
        out["textPrompt"] = "*** Sensitive Data Redacted ***"
    return out
