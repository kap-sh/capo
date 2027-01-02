"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#TextToSqlConfigurationType``."""

from typing import Literal, TypeAlias

TextToSqlConfigurationType: TypeAlias = Literal["KNOWLEDGE_BASE",]


# --- restJson1 ser/de ---
def _serialize_json(value: TextToSqlConfigurationType) -> str:
    return value
