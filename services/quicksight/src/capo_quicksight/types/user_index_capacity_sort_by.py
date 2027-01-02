"""Generated from Smithy shape ``com.amazonaws.quicksight#UserIndexCapacitySortBy``."""

from typing import Literal, TypeAlias

"""<p>The field to sort user index capacity results by.</p>"""
UserIndexCapacitySortBy: TypeAlias = Literal["TOTAL_CAPACITY_BYTES",]


# --- restJson1 ser/de ---
def _serialize_json(value: UserIndexCapacitySortBy) -> str:
    return value
