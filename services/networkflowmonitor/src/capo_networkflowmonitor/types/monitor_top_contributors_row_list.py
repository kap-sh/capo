"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#MonitorTopContributorsRowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.monitor_top_contributors_row

MonitorTopContributorsRowList: TypeAlias = list[
    "capo_networkflowmonitor.types.monitor_top_contributors_row.MonitorTopContributorsRow"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MonitorTopContributorsRowList:
    import capo_networkflowmonitor.types.monitor_top_contributors_row

    out: MonitorTopContributorsRowList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types.monitor_top_contributors_row._deserialize_json(
                item
            )
        )
    return out
