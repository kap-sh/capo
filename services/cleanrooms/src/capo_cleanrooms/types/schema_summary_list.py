"""Generated from Smithy shape ``com.amazonaws.cleanrooms#SchemaSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.schema_summary

SchemaSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.schema_summary.SchemaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaSummaryList:
    import capo_cleanrooms.types.schema_summary

    out: SchemaSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.schema_summary._deserialize_json(item))
    return out
