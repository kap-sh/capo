"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankingMetadataSelectionMode``."""

from typing import Literal, TypeAlias

RerankingMetadataSelectionMode: TypeAlias = Literal[
    "SELECTIVE",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankingMetadataSelectionMode) -> str:
    return value
