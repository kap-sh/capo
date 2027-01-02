"""Generated from Smithy shape ``com.amazonaws.datazone#ListNotificationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.domain_id
    import capo_datazone.types.max_results
    import capo_datazone.types.notification_subjects
    import capo_datazone.types.notification_type
    import capo_datazone.types.pagination_token
    import capo_datazone.types.task_status


class ListNotificationsInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain.</p>"""
    type: "capo_datazone.types.notification_type.NotificationType"
    """<p>The type of notifications.</p>"""
    after_timestamp: NotRequired["datetime.datetime"]
    """<p>The time after which you want to list notifications.</p>"""
    before_timestamp: NotRequired["datetime.datetime"]
    """<p>The time before which you want to list notifications.</p>"""
    subjects: NotRequired[
        "capo_datazone.types.notification_subjects.NotificationSubjects"
    ]
    """<p>The subjects of notifications.</p>"""
    task_status: NotRequired["capo_datazone.types.task_status.TaskStatus"]
    """<p>The task status of notifications.</p>"""
    max_results: NotRequired["capo_datazone.types.max_results.MaxResults"]
    """<p>The maximum number of notifications to return in a single call to <code>ListNotifications</code>. When the number of notifications to be listed is greater than the value of <code>MaxResults</code>, the response contains a <code>NextToken</code> value that you can use in a subsequent call to <code>ListNotifications</code> to list the next set of notifications.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of notifications is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of notifications, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListNotifications</code> to list the next set of notifications.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNotificationsInput) -> dict:
    out: dict = {}
    return out
