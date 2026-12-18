"""Generated from Smithy shape ``com.amazonaws.notifications#ListManagedNotificationChildEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_notifications.types.account_id
    import capo_notifications.types.locale_code
    import capo_notifications.types.managed_notification_event_arn
    import capo_notifications.types.next_token
    import capo_notifications.types.organizational_unit_id


class ListManagedNotificationChildEventsRequest(TypedDict, closed=True):
    aggregate_managed_notification_event_arn: "capo_notifications.types.managed_notification_event_arn.ManagedNotificationEventArn"
    """<p>The Amazon Resource Name (ARN) of the <code>ManagedNotificationEvent</code>.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The earliest time of events to return from this call.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>Latest time of events to return from this call.</p>"""
    locale: NotRequired["capo_notifications.types.locale_code.LocaleCode"]
    """<p>The locale code of the language used for the retrieved <code>NotificationEvent</code>. The default locale is English.<code>en_US</code>.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to be returned in this call. Defaults to 20.</p>"""
    related_account: NotRequired["capo_notifications.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID associated with the Managed Notification Child Events.</p>"""
    organizational_unit_id: NotRequired[
        "capo_notifications.types.organizational_unit_id.OrganizationalUnitId"
    ]
    """<p>The identifier of the Amazon Web Services Organizations organizational unit (OU) associated with the Managed Notification Child Events.</p>"""
    next_token: NotRequired["capo_notifications.types.next_token.NextToken"]
    """<p>The start token for paginated calls. Retrieved from the response of a previous ListManagedNotificationChannelAssociations call. Next token uses Base64 encoding.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedNotificationChildEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListManagedNotificationChildEventsRequest:
    out: ListManagedNotificationChildEventsRequest = {}  # type: ignore[typeddict-item]
    if data.get("aggregateManagedNotificationEventArn") is not None:
        out["aggregate_managed_notification_event_arn"] = data[
            "aggregateManagedNotificationEventArn"
        ]
    else:
        out["aggregate_managed_notification_event_arn"] = ""
    if data.get("startTime") is not None:
        import datetime

        out["start_time"] = datetime.datetime.fromisoformat(
            data["startTime"].replace("Z", "+00:00")
        )
    if data.get("endTime") is not None:
        import datetime

        out["end_time"] = datetime.datetime.fromisoformat(
            data["endTime"].replace("Z", "+00:00")
        )
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("relatedAccount") is not None:
        out["related_account"] = data["relatedAccount"]
    if data.get("organizationalUnitId") is not None:
        out["organizational_unit_id"] = data["organizationalUnitId"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
