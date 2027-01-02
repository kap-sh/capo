"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankingConfigurationType``."""

from typing import Literal, TypeAlias

RerankingConfigurationType: TypeAlias = Literal["BEDROCK_RERANKING_MODEL",]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankingConfigurationType) -> str:
    return value
