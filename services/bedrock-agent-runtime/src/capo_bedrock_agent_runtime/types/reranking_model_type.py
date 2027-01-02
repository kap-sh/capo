"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankingModelType``."""

from typing import Literal, TypeAlias

RerankingModelType: TypeAlias = Literal[
    "CUSTOM",
    "MANAGED",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankingModelType) -> str:
    return value
