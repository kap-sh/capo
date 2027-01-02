"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AnalyzableServerSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.analyzable_server_summary

AnalyzableServerSummaryList: TypeAlias = list[
    "capo_migrationhubstrategy.types.analyzable_server_summary.AnalyzableServerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyzableServerSummaryList:
    import capo_migrationhubstrategy.types.analyzable_server_summary

    out: AnalyzableServerSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.analyzable_server_summary._deserialize_json(
                item
            )
        )
    return out
