"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ManagedSearchRerankingConfigurationType``."""

from typing import Literal, TypeAlias

"""<p>The type of reranking configuration for managed search.</p>"""
ManagedSearchRerankingConfigurationType: TypeAlias = Literal["BEDROCK_RERANKING_MODEL",]


# --- restJson1 ser/de ---
def _serialize_json(value: ManagedSearchRerankingConfigurationType) -> str:
    return value
