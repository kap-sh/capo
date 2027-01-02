"""Generated from Smithy shape ``com.amazonaws.networkmonitor#MonitorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmonitor.types.monitor_summary

MonitorList: TypeAlias = list[
    "capo_networkmonitor.types.monitor_summary.MonitorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MonitorList:
    import capo_networkmonitor.types.monitor_summary

    out: MonitorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmonitor.types.monitor_summary._deserialize_json(item))
    return out
