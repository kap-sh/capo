"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#LanguageRuntime``."""

from typing import Literal, TypeAlias

LanguageRuntime: TypeAlias = Literal[
    "nodejs",
    "deno",
    "python",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LanguageRuntime) -> str:
    return value
