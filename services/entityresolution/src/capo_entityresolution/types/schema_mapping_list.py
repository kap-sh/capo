"""Generated from Smithy shape ``com.amazonaws.entityresolution#SchemaMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.schema_mapping_summary

SchemaMappingList: TypeAlias = list[
    "capo_entityresolution.types.schema_mapping_summary.SchemaMappingSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaMappingList:
    import capo_entityresolution.types.schema_mapping_summary

    out: SchemaMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.schema_mapping_summary._deserialize_json(item)
        )
    return out
