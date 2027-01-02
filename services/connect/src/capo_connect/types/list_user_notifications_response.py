"""Generated from Smithy shape ``com.amazonaws.connect#ListUserNotificationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.user_notification_summary_list


class ListUserNotificationsResponse(TypedDict, closed=True):
    user_notifications: NotRequired[
        "capo_connect.types.user_notification_summary_list.UserNotificationSummaryList"
    ]
    """<p>A list of notifications sent to the specified user.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>The token for the next set of results. If present, there are more results available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUserNotificationsResponse:
    out: ListUserNotificationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserNotifications") is not None:
        import capo_connect.types.user_notification_summary_list

        out["user_notifications"] = (
            capo_connect.types.user_notification_summary_list._deserialize_json(
                data["UserNotifications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
