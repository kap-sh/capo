"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#PromptVariableValues``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class PromptVariableValuesTextMember(TypedDict, closed=True):
    text: "str"


PromptVariableValues: TypeAlias = PromptVariableValuesTextMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: PromptVariableValues) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PromptVariableValues: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("PromptVariableValues: no variant present")
