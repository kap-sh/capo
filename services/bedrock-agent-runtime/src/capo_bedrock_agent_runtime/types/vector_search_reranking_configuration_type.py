"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#VectorSearchRerankingConfigurationType``."""

from typing import Literal, TypeAlias

VectorSearchRerankingConfigurationType: TypeAlias = Literal["BEDROCK_RERANKING_MODEL",]


# --- restJson1 ser/de ---
def _serialize_json(value: VectorSearchRerankingConfigurationType) -> str:
    return value
