"""Generated from Smithy shape ``com.amazonaws.schemas#__listOfSchemaSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.schema_summary

__listOfSchemaSummary: TypeAlias = list[
    "capo_schemas.types.schema_summary.SchemaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSchemaSummary:
    import capo_schemas.types.schema_summary

    out: __listOfSchemaSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_schemas.types.schema_summary._deserialize_json(item))
    return out
