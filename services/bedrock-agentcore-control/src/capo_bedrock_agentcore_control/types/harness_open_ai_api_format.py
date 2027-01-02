"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessOpenAiApiFormat``."""

from typing import Literal, TypeAlias, cast

HarnessOpenAiApiFormat: TypeAlias = Literal[
    "chat_completions",
    "responses",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessOpenAiApiFormat) -> str:
    return value


def _deserialize_json(data: str) -> HarnessOpenAiApiFormat:
    return cast(HarnessOpenAiApiFormat, data)
