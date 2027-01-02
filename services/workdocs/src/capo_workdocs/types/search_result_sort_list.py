"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchResultSortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.search_sort_result

SearchResultSortList: TypeAlias = list[
    "capo_workdocs.types.search_sort_result.SearchSortResult"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResultSortList) -> list:
    import capo_workdocs.types.search_sort_result

    out: list = []
    for item in value:
        out.append(capo_workdocs.types.search_sort_result._serialize_json(item))
    return out
