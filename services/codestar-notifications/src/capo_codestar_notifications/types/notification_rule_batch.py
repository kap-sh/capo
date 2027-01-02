"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#NotificationRuleBatch``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_notifications.types.notification_rule_summary

NotificationRuleBatch: TypeAlias = list[
    "capo_codestar_notifications.types.notification_rule_summary.NotificationRuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationRuleBatch:
    import capo_codestar_notifications.types.notification_rule_summary

    out: NotificationRuleBatch = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codestar_notifications.types.notification_rule_summary._deserialize_json(
                item
            )
        )
    return out
