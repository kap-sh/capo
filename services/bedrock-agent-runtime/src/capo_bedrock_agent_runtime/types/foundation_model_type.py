"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FoundationModelType``."""

from typing import Literal, TypeAlias

"""<p>The type of foundation model.</p>"""
FoundationModelType: TypeAlias = Literal[
    "CUSTOM",
    "MANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FoundationModelType) -> str:
    return value
