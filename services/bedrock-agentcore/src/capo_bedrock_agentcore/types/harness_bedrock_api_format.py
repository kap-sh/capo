"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessBedrockApiFormat``."""

from typing import Literal, TypeAlias

HarnessBedrockApiFormat: TypeAlias = Literal[
    "converse_stream",
    "responses",
    "chat_completions",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessBedrockApiFormat) -> str:
    return value
