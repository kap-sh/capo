"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CacheTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.cache_tag

CacheTagList: TypeAlias = list["capo_amplifygen3.types.cache_tag.CacheTag"]


# --- restJson1 ser/de ---
def serialize_json(value: CacheTagList) -> list:
    return list(value)


def deserialize_json(data: list) -> CacheTagList:
    return [item for item in data if item is not None]
