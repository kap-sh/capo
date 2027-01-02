"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IdMappingTableSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.id_mapping_table_summary

IdMappingTableSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.id_mapping_table_summary.IdMappingTableSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdMappingTableSummaryList:
    import capo_cleanrooms.types.id_mapping_table_summary

    out: IdMappingTableSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.id_mapping_table_summary._deserialize_json(item)
        )
    return out
