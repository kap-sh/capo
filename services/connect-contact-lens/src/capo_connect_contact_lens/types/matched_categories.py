"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#MatchedCategories``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.category_name

MatchedCategories: TypeAlias = list[
    "capo_connect_contact_lens.types.category_name.CategoryName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchedCategories:
    return [item for item in data if item is not None]
