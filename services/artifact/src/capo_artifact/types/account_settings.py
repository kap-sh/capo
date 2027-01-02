"""Generated from Smithy shape ``com.amazonaws.artifact#AccountSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.notification_subscription_status


class AccountSettings(TypedDict, closed=True):
    notification_subscription_status: NotRequired[
        "capo_artifact.types.notification_subscription_status.NotificationSubscriptionStatus"
    ]
    """<p>Notification subscription status of the customer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountSettings:
    out: AccountSettings = {}  # type: ignore[typeddict-item]
    if data.get("notificationSubscriptionStatus") is not None:
        import capo_artifact.types.notification_subscription_status

        out["notification_subscription_status"] = (
            capo_artifact.types.notification_subscription_status._deserialize_json(
                data["notificationSubscriptionStatus"]
            )
        )
    return out
