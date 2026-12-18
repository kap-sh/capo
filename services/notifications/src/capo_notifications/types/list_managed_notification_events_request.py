"""Generated from Smithy shape ``com.amazonaws.notifications#ListManagedNotificationEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_notifications.types.account_id
    import capo_notifications.types.locale_code
    import capo_notifications.types.next_token
    import capo_notifications.types.organizational_unit_id
    import capo_notifications.types.source


class ListManagedNotificationEventsRequest(TypedDict, closed=True):
    start_time: NotRequired["datetime.datetime"]
    """<p>The earliest time of events to return from this call.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>Latest time of events to return from this call.</p>"""
    locale: NotRequired["capo_notifications.types.locale_code.LocaleCode"]
    """<p>The locale code of the language used for the retrieved NotificationEvent. The default locale is English (en_US).</p>"""
    source: NotRequired["capo_notifications.types.source.Source"]
    """<p>The Amazon Web Services service the event originates from. For example aws.cloudwatch.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to be returned in this call. Defaults to 20.</p>"""
    next_token: NotRequired["capo_notifications.types.next_token.NextToken"]
    """<p>The start token for paginated calls. Retrieved from the response of a previous <code>ListManagedNotificationChannelAssociations</code> call. Next token uses Base64 encoding.</p>"""
    organizational_unit_id: NotRequired[
        "capo_notifications.types.organizational_unit_id.OrganizationalUnitId"
    ]
    """<p>The Organizational Unit Id that an Amazon Web Services account belongs to.</p>"""
    related_account: NotRequired["capo_notifications.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID associated with the Managed Notification Events.</p>"""
    include_sensitive_events: NotRequired["bool"]
    """<p>Specifies whether to include sensitive events in the result. By default, only non-sensitive events are returned. The <code>notifications:AccessSensitiveEvents</code> permission controls access to sensitive events.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedNotificationEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListManagedNotificationEventsRequest:
    out: ListManagedNotificationEventsRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("organizationalUnitId") is not None:
        out["organizational_unit_id"] = data["organizationalUnitId"]
    if data.get("relatedAccount") is not None:
        out["related_account"] = data["relatedAccount"]
    if data.get("includeSensitiveEvents") is not None:
        out["include_sensitive_events"] = data["includeSensitiveEvents"]
    return out
