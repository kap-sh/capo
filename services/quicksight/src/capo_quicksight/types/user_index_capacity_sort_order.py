"""Generated from Smithy shape ``com.amazonaws.quicksight#UserIndexCapacitySortOrder``."""

from typing import Literal, TypeAlias

"""<p>The sort order for user index capacity results.</p>"""
UserIndexCapacitySortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserIndexCapacitySortOrder) -> str:
    return value
