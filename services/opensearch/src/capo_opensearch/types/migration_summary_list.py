"""Generated from Smithy shape ``com.amazonaws.opensearch#MigrationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.migration_summary

MigrationSummaryList: TypeAlias = list[
    "capo_opensearch.types.migration_summary.MigrationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MigrationSummaryList:
    import capo_opensearch.types.migration_summary

    out: MigrationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.migration_summary._deserialize_json(item))
    return out
