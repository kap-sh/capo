"""Generated from Smithy shape ``com.amazonaws.rum#AppMonitorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.app_monitor_summary

AppMonitorSummaryList: TypeAlias = list[
    "capo_rum.types.app_monitor_summary.AppMonitorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppMonitorSummaryList:
    import capo_rum.types.app_monitor_summary

    out: AppMonitorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rum.types.app_monitor_summary._deserialize_json(item))
    return out
