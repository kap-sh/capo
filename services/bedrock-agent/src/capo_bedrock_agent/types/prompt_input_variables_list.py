"""Generated from Smithy shape ``com.amazonaws.bedrockagent#PromptInputVariablesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.prompt_input_variable

PromptInputVariablesList: TypeAlias = list[
    "capo_bedrock_agent.types.prompt_input_variable.PromptInputVariable"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PromptInputVariablesList) -> list:
    import capo_bedrock_agent.types.prompt_input_variable

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent.types.prompt_input_variable._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PromptInputVariablesList:
    import capo_bedrock_agent.types.prompt_input_variable

    out: PromptInputVariablesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.prompt_input_variable._deserialize_json(item)
        )
    return out
