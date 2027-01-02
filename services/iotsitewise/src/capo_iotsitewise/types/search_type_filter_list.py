"""Generated from Smithy shape ``com.amazonaws.iotsitewise#SearchTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.search_type

SearchTypeFilterList: TypeAlias = list["capo_iotsitewise.types.search_type.SearchType"]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTypeFilterList) -> list:
    import capo_iotsitewise.types.search_type

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.search_type._serialize_json(item))
    return out
