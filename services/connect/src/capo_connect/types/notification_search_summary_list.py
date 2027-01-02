"""Generated from Smithy shape ``com.amazonaws.connect#NotificationSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.notification_search_summary

NotificationSearchSummaryList: TypeAlias = list[
    "capo_connect.types.notification_search_summary.NotificationSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationSearchSummaryList:
    import capo_connect.types.notification_search_summary

    out: NotificationSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.notification_search_summary._deserialize_json(item)
        )
    return out
