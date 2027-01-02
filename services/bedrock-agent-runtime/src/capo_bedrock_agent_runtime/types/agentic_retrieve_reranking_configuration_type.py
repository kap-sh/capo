"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveRerankingConfigurationType``."""

from typing import Literal, TypeAlias

"""<p>The type of reranking configuration.</p>"""
AgenticRetrieveRerankingConfigurationType: TypeAlias = Literal[
    "BEDROCK_RERANKING_MODEL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveRerankingConfigurationType) -> str:
    return value
