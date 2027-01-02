"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#MonitorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.monitor_summary

MonitorList: TypeAlias = list[
    "capo_networkflowmonitor.types.monitor_summary.MonitorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MonitorList:
    import capo_networkflowmonitor.types.monitor_summary

    out: MonitorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types.monitor_summary._deserialize_json(item)
        )
    return out
