"""Generated from Smithy shape ``com.amazonaws.wellarchitected#NotificationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.notification_summary

NotificationSummaries: TypeAlias = list[
    "capo_wellarchitected.types.notification_summary.NotificationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationSummaries:
    import capo_wellarchitected.types.notification_summary

    out: NotificationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.notification_summary._deserialize_json(item)
        )
    return out
