"""Generated from Smithy shape ``com.amazonaws.sesv2#Topic``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.description
    import capo_sesv2.types.display_name
    import capo_sesv2.types.feature_status
    import capo_sesv2.types.subscription_status
    import capo_sesv2.types.topic_name


class Topic(TypedDict, closed=True):
    topic_name: "capo_sesv2.types.topic_name.TopicName"
    """<p>The name of the topic.</p>"""
    display_name: "capo_sesv2.types.display_name.DisplayName"
    """<p>The name of the topic the contact will see.</p>"""
    description: NotRequired["capo_sesv2.types.description.Description"]
    """<p>A description of what the topic is about, which the contact will see.</p>"""
    default_subscription_status: (
        "capo_sesv2.types.subscription_status.SubscriptionStatus"
    )
    """<p>The default subscription status to be applied to a contact if the contact has not noted their preference for subscribing to a topic.</p>"""
    subscription_management: NotRequired[
        "capo_sesv2.types.feature_status.FeatureStatus"
    ]
    """<p>Specifies whether Amazon SES manages subscriptions for the topic. If the value is <code>DISABLED</code>, Amazon SES doesn't add an unsubscribe link or unsubscribe headers for the topic to your emails, and doesn't check subscriptions to the topic before it sends. If you don't specify a value, the topic uses <code>ENABLED</code>.</p> <p>You set this value when you create the topic. An <code>UpdateContactList</code> request that specifies a different value for an existing topic fails. If you don't specify a value, or you specify the stored value, the stored value doesn't change.</p> <p>A topic whose value is <code>DISABLED</code> isn't in <code>TopicDefaultPreferences</code>, and isn't in the <code>TopicPreferences</code> of a <code>GetContact</code> or <code>ListContacts</code> response, even when the contact has an explicit preference for it. Amazon SES still stores that preference.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Topic) -> dict:
    out: dict = {}
    out["TopicName"] = value["topic_name"]
    out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_sesv2.types.subscription_status

    out["DefaultSubscriptionStatus"] = (
        capo_sesv2.types.subscription_status._serialize_json(
            value["default_subscription_status"]
        )
    )
    if "subscription_management" in value:
        import capo_sesv2.types.feature_status

        out["SubscriptionManagement"] = capo_sesv2.types.feature_status._serialize_json(
            value["subscription_management"]
        )
    return out


def _deserialize_json(data: dict) -> Topic:
    out: Topic = {}  # type: ignore[typeddict-item]
    if data.get("TopicName") is not None:
        out["topic_name"] = data["TopicName"]
    else:
        out["topic_name"] = ""
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    else:
        out["display_name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DefaultSubscriptionStatus") is not None:
        import capo_sesv2.types.subscription_status

        out["default_subscription_status"] = (
            capo_sesv2.types.subscription_status._deserialize_json(
                data["DefaultSubscriptionStatus"]
            )
        )
    else:
        import typing

        out["default_subscription_status"] = typing.cast(
            "capo_sesv2.types.subscription_status.SubscriptionStatus", ""
        )
    if data.get("SubscriptionManagement") is not None:
        import capo_sesv2.types.feature_status

        out["subscription_management"] = (
            capo_sesv2.types.feature_status._deserialize_json(
                data["SubscriptionManagement"]
            )
        )
    return out
