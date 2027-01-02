"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RAGStopSequences``."""

from typing import TypeAlias

RAGStopSequences: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: RAGStopSequences) -> list:
    return list(value)
