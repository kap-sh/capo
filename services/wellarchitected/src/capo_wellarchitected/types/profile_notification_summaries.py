"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileNotificationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_notification_summary

ProfileNotificationSummaries: TypeAlias = list[
    "capo_wellarchitected.types.profile_notification_summary.ProfileNotificationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileNotificationSummaries:
    import capo_wellarchitected.types.profile_notification_summary

    out: ProfileNotificationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.profile_notification_summary._deserialize_json(
                item
            )
        )
    return out
