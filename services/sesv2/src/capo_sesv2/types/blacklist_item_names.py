"""Generated from Smithy shape ``com.amazonaws.sesv2#BlacklistItemNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.blacklist_item_name

BlacklistItemNames: TypeAlias = list[
    "capo_sesv2.types.blacklist_item_name.BlacklistItemName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BlacklistItemNames) -> list:
    return list(value)
