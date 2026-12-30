"""Generated from Smithy shape ``com.amazonaws.context#SearchAgentContextType``."""

from typing import Literal, TypeAlias

"""<p>The SearchAgentContext search strategy.</p>"""
SearchAgentContextType: TypeAlias = Literal[
    "KEYWORD",
    "SEMANTIC",
    "AUTO",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchAgentContextType) -> str:
    return value
