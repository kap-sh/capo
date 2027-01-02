"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PromptCachingMode``."""

from typing import Literal, TypeAlias, cast

PromptCachingMode: TypeAlias = Literal[
    "MODEL_DEFAULT",
    "SERVICE_MANAGED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PromptCachingMode) -> str:
    return value


def _deserialize_json(data: str) -> PromptCachingMode:
    return cast(PromptCachingMode, data)
