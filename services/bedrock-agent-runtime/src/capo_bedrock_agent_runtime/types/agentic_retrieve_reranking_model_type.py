"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveRerankingModelType``."""

from typing import Literal, TypeAlias

"""<p>The type of reranking model.</p>"""
AgenticRetrieveRerankingModelType: TypeAlias = Literal[
    "CUSTOM",
    "MANAGED",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveRerankingModelType) -> str:
    return value
