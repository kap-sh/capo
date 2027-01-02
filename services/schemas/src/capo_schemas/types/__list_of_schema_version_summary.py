"""Generated from Smithy shape ``com.amazonaws.schemas#__listOfSchemaVersionSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.schema_version_summary

__listOfSchemaVersionSummary: TypeAlias = list[
    "capo_schemas.types.schema_version_summary.SchemaVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSchemaVersionSummary:
    import capo_schemas.types.schema_version_summary

    out: __listOfSchemaVersionSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_schemas.types.schema_version_summary._deserialize_json(item))
    return out
