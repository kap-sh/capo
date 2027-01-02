"""Generated from Smithy shape ``com.amazonaws.deadline#MonitorSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.monitor_summary

MonitorSummaries: TypeAlias = list["capo_deadline.types.monitor_summary.MonitorSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MonitorSummaries:
    import capo_deadline.types.monitor_summary

    out: MonitorSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.monitor_summary._deserialize_json(item))
    return out
