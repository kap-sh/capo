"""Generated from Smithy shape ``com.amazonaws.context#SearchAgentContextType``."""

from typing import Literal, TypeAlias, cast

"""<p>The SearchAgentContext search strategy.</p>"""
SearchAgentContextType: TypeAlias = Literal[
    "KEYWORD",
    "SEMANTIC",
    "AUTO",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchAgentContextType) -> str:
    return value


def deserialize_cbor(data: str) -> SearchAgentContextType:
    return cast(SearchAgentContextType, data)
