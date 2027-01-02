"""Generated from Smithy shape ``com.amazonaws.agentregistry#SearchType``."""

from typing import Literal, TypeAlias, cast

"""<p> Specifies the ranking method for a search request.</p>"""
SearchType: TypeAlias = Literal[
    "HYBRID",
    "SEMANTIC",
    "KEYWORD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchType) -> str:
    return value


def _deserialize_json(data: str) -> SearchType:
    return cast(SearchType, data)
