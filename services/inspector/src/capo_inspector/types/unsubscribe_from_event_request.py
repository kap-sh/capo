"""Generated from Smithy shape ``com.amazonaws.inspector#UnsubscribeFromEventRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.arn
    import capo_inspector.types.inspector_event


class UnsubscribeFromEventRequest(TypedDict, closed=True):
    resource_arn: "capo_inspector.types.arn.Arn"
    """<p>The ARN of the assessment template that is used during the event for which you want to stop receiving SNS notifications.</p>"""
    event: "capo_inspector.types.inspector_event.InspectorEvent"
    """<p>The event for which you want to stop receiving SNS notifications.</p>"""
    topic_arn: "capo_inspector.types.arn.Arn"
    """<p>The ARN of the SNS topic to which SNS notifications are sent.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UnsubscribeFromEventRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_inspector.types.inspector_event

    out["event"] = capo_inspector.types.inspector_event._serialize_aws_json_1_1(
        value["event"]
    )
    out["topicArn"] = value["topic_arn"]
    return out
