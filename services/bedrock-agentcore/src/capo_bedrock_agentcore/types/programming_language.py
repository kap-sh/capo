"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ProgrammingLanguage``."""

from typing import Literal, TypeAlias

ProgrammingLanguage: TypeAlias = Literal[
    "python",
    "javascript",
    "typescript",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProgrammingLanguage) -> str:
    return value
