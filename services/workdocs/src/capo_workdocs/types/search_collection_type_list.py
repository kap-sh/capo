"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchCollectionTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.search_collection_type

SearchCollectionTypeList: TypeAlias = list[
    "capo_workdocs.types.search_collection_type.SearchCollectionType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchCollectionTypeList) -> list:
    import capo_workdocs.types.search_collection_type

    out: list = []
    for item in value:
        out.append(capo_workdocs.types.search_collection_type._serialize_json(item))
    return out
