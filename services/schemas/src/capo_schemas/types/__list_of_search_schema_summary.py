"""Generated from Smithy shape ``com.amazonaws.schemas#__listOfSearchSchemaSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.search_schema_summary

__listOfSearchSchemaSummary: TypeAlias = list[
    "capo_schemas.types.search_schema_summary.SearchSchemaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSearchSchemaSummary:
    import capo_schemas.types.search_schema_summary

    out: __listOfSearchSchemaSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_schemas.types.search_schema_summary._deserialize_json(item))
    return out
