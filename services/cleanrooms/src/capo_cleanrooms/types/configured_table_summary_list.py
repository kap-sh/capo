"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_summary

ConfiguredTableSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.configured_table_summary.ConfiguredTableSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredTableSummaryList:
    import capo_cleanrooms.types.configured_table_summary

    out: ConfiguredTableSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.configured_table_summary._deserialize_json(item)
        )
    return out
