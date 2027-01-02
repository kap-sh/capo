"""Generated from Smithy shape ``com.amazonaws.mturk#SendTestEventNotificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.event_type
    import capo_mturk.types.notification_specification


class SendTestEventNotificationRequest(TypedDict, closed=True):
    notification: (
        "capo_mturk.types.notification_specification.NotificationSpecification"
    )
    """<p> The notification specification to test. This value is identical to the value you would provide to the UpdateNotificationSettings operation when you establish the notification specification for a HIT type. </p>"""
    test_event_type: "capo_mturk.types.event_type.EventType"
    """<p> The event to simulate to test the notification specification. This event is included in the test message even if the notification specification does not include the event type. The notification specification does not filter out the test event. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SendTestEventNotificationRequest) -> dict:
    out: dict = {}
    import capo_mturk.types.notification_specification

    out["Notification"] = (
        capo_mturk.types.notification_specification._serialize_aws_json_1_1(
            value["notification"]
        )
    )
    import capo_mturk.types.event_type

    out["TestEventType"] = capo_mturk.types.event_type._serialize_aws_json_1_1(
        value["test_event_type"]
    )
    return out
