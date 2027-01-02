"""Generated from Smithy shape ``com.amazonaws.entityresolution#UniqueIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.header_safe_unique_id

UniqueIdList: TypeAlias = list[
    "capo_entityresolution.types.header_safe_unique_id.HeaderSafeUniqueId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UniqueIdList) -> list:
    return list(value)
