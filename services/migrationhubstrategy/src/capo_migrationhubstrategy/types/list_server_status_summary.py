"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListServerStatusSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.server_status_summary

ListServerStatusSummary: TypeAlias = list[
    "capo_migrationhubstrategy.types.server_status_summary.ServerStatusSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListServerStatusSummary:
    import capo_migrationhubstrategy.types.server_status_summary

    out: ListServerStatusSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.server_status_summary._deserialize_json(
                item
            )
        )
    return out
