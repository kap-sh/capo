"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ActionGroupSignature``."""

from typing import Literal, TypeAlias

ActionGroupSignature: TypeAlias = Literal[
    "AMAZON.UserInput",
    "AMAZON.CodeInterpreter",
    "ANTHROPIC.Computer",
    "ANTHROPIC.Bash",
    "ANTHROPIC.TextEditor",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ActionGroupSignature) -> str:
    return value
