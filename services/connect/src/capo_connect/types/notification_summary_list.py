"""Generated from Smithy shape ``com.amazonaws.connect#NotificationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.notification

NotificationSummaryList: TypeAlias = list[
    "capo_connect.types.notification.Notification"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationSummaryList:
    import capo_connect.types.notification

    out: NotificationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.notification._deserialize_json(item))
    return out
