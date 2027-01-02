"""Generated from Smithy shape ``com.amazonaws.bedrockagent#VectorSearchRerankingConfigurationType``."""

from typing import Literal, TypeAlias, cast

VectorSearchRerankingConfigurationType: TypeAlias = Literal["BEDROCK_RERANKING_MODEL",]


# --- restJson1 ser/de ---
def _serialize_json(value: VectorSearchRerankingConfigurationType) -> str:
    return value


def _deserialize_json(data: str) -> VectorSearchRerankingConfigurationType:
    return cast(VectorSearchRerankingConfigurationType, data)
