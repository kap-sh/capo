"""Generated from Smithy shape ``com.amazonaws.budgets#Notifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.notification

Notifications: TypeAlias = list["capo_budgets.types.notification.Notification"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Notifications:
    import capo_budgets.types.notification

    out: Notifications = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.notification._deserialize_aws_json_1_1(item))
    return out
