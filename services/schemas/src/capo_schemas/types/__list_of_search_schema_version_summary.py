"""Generated from Smithy shape ``com.amazonaws.schemas#__listOfSearchSchemaVersionSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.search_schema_version_summary

__listOfSearchSchemaVersionSummary: TypeAlias = list[
    "capo_schemas.types.search_schema_version_summary.SearchSchemaVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSearchSchemaVersionSummary:
    import capo_schemas.types.search_schema_version_summary

    out: __listOfSearchSchemaVersionSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_schemas.types.search_schema_version_summary._deserialize_json(item)
        )
    return out
