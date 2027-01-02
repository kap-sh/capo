"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SortOrder``."""

from typing import Literal, TypeAlias

"""<p>The order in which to sort results.</p>"""
SortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortOrder) -> str:
    return value
