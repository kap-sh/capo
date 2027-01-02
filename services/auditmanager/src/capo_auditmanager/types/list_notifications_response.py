"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListNotificationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.notifications
    import capo_auditmanager.types.token


class ListNotificationsResponse(TypedDict, closed=True):
    notifications: NotRequired["capo_auditmanager.types.notifications.Notifications"]
    """<p> The returned list of notifications. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p> The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNotificationsResponse:
    out: ListNotificationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("notifications") is not None:
        import capo_auditmanager.types.notifications

        out["notifications"] = capo_auditmanager.types.notifications._deserialize_json(
            data["notifications"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListNotificationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "notifications" in value:
        import capo_auditmanager.types.notifications

        out["notifications"] = capo_auditmanager.types.notifications._redact_sensitive(
            value["notifications"]
        )
    return out
