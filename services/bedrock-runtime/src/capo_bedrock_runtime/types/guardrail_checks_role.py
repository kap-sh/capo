"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksRole``."""

from typing import Literal, TypeAlias

"""<p>The role of the message sender in the conversation.</p>"""
GuardrailChecksRole: TypeAlias = Literal[
    "user",
    "assistant",
    "system",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailChecksRole) -> str:
    return value
