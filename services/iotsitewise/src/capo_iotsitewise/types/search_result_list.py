"""Generated from Smithy shape ``com.amazonaws.iotsitewise#SearchResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.search_result

SearchResultList: TypeAlias = list["capo_iotsitewise.types.search_result.SearchResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SearchResultList:
    import capo_iotsitewise.types.search_result

    out: SearchResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.search_result._deserialize_json(item))
    return out
