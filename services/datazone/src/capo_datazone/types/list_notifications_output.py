"""Generated from Smithy shape ``com.amazonaws.datazone#ListNotificationsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.notifications_list
    import capo_datazone.types.pagination_token


class ListNotificationsOutput(TypedDict, closed=True):
    notifications: NotRequired[
        "capo_datazone.types.notifications_list.NotificationsList"
    ]
    """<p>The results of the <code>ListNotifications</code> action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of notifications is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of notifications, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListNotifications</code> to list the next set of notifications.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNotificationsOutput:
    out: ListNotificationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("notifications") is not None:
        import capo_datazone.types.notifications_list

        out["notifications"] = capo_datazone.types.notifications_list._deserialize_json(
            data["notifications"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListNotificationsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "notifications" in value:
        import capo_datazone.types.notifications_list

        out["notifications"] = capo_datazone.types.notifications_list._redact_sensitive(
            value["notifications"]
        )
    return out
