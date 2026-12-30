"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessOpenAiApiFormat``."""

from typing import Literal, TypeAlias

HarnessOpenAiApiFormat: TypeAlias = Literal[
    "chat_completions",
    "responses",
]


# --- restJson1 ser/de ---
def serialize_json(value: HarnessOpenAiApiFormat) -> str:
    return value
