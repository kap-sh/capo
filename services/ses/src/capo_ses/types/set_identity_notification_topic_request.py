"""Generated from Smithy shape ``com.amazonaws.ses#SetIdentityNotificationTopicRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.identity
    import capo_ses.types.notification_topic
    import capo_ses.types.notification_type


class SetIdentityNotificationTopicRequest(TypedDict, closed=True):
    identity: "capo_ses.types.identity.Identity"
    """<p>The identity (email address or domain) for the Amazon SNS topic.</p> <important> <p>You can only specify a verified identity for this parameter.</p> </important> <p>You can specify an identity by using its name or by using its Amazon Resource Name (ARN). The following examples are all valid identities: <code>sender@example.com</code>, <code>example.com</code>, <code>arn:aws:ses:us-east-1:123456789012:identity/example.com</code>.</p>"""
    notification_type: "capo_ses.types.notification_type.NotificationType"
    """<p>The type of notifications that are published to the specified Amazon SNS topic.</p>"""
    sns_topic: NotRequired["capo_ses.types.notification_topic.NotificationTopic"]
    """<p>The Amazon Resource Name (ARN) of the Amazon SNS topic. If the parameter is omitted from the request or a null value is passed, <code>SnsTopic</code> is cleared and publishing is disabled.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetIdentityNotificationTopicRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Identity", str(value["identity"])))
    import capo_ses.types.notification_type

    capo_ses.types.notification_type._serialize_query(
        value["notification_type"], pairs, f"{key_prefix}NotificationType"
    )
    if "sns_topic" in value:
        pairs.append((f"{key_prefix}SnsTopic", str(value["sns_topic"])))
