"""Generated from Smithy shape ``com.amazonaws.internetmonitor#MonitorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_internetmonitor.types.monitor

MonitorList: TypeAlias = list["capo_internetmonitor.types.monitor.Monitor"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MonitorList:
    import capo_internetmonitor.types.monitor

    out: MonitorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_internetmonitor.types.monitor._deserialize_json(item))
    return out
