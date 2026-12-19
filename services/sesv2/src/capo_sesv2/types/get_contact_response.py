"""Generated from Smithy shape ``com.amazonaws.sesv2#GetContactResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.attributes_data
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.default_contact_subscription_status
    import capo_sesv2.types.email_address
    import capo_sesv2.types.timestamp
    import capo_sesv2.types.topic_preference_list
    import capo_sesv2.types.unsubscribe_all


class GetContactResponse(TypedDict, closed=True):
    contact_list_name: NotRequired["capo_sesv2.types.contact_list_name.ContactListName"]
    """<p>The name of the contact list to which the contact belongs.</p>"""
    email_address: NotRequired["capo_sesv2.types.email_address.EmailAddress"]
    """<p>The contact's email address.</p>"""
    topic_preferences: NotRequired[
        "capo_sesv2.types.topic_preference_list.TopicPreferenceList"
    ]
    """<p>The contact's preference for being opted-in to or opted-out of a topic. This list doesn't include topics whose <code>SubscriptionManagement</code> is <code>DISABLED</code>.</p>"""
    topic_default_preferences: NotRequired[
        "capo_sesv2.types.topic_preference_list.TopicPreferenceList"
    ]
    """<p>The default topic preferences applied to the contact. This list doesn't include topics whose <code>SubscriptionManagement</code> is <code>DISABLED</code>.</p>"""
    unsubscribe_all: "capo_sesv2.types.unsubscribe_all.UnsubscribeAll"
    """<p>A boolean value status noting if the contact is unsubscribed from all contact list topics.</p>"""
    attributes_data: NotRequired["capo_sesv2.types.attributes_data.AttributesData"]
    """<p>The attribute data attached to a contact.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>A timestamp noting when the contact was created.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>A timestamp noting the last time the contact's information was updated.</p>"""
    contact_expiry_time: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time at or after which Amazon SES deletes the contact, unless the contact opts in to a topic or you set <code>DefaultSubscriptionStatus</code> to <code>INHERIT</code>. If this value is absent, Amazon SES doesn't delete the contact.</p>"""
    default_subscription_status: NotRequired[
        "capo_sesv2.types.default_contact_subscription_status.DefaultContactSubscriptionStatus"
    ]
    """<p>The default subscription status of the contact.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetContactResponse) -> dict:
    out: dict = {}
    if "contact_list_name" in value:
        out["ContactListName"] = value["contact_list_name"]
    if "email_address" in value:
        out["EmailAddress"] = value["email_address"]
    if "topic_preferences" in value:
        import capo_sesv2.types.topic_preference_list

        out["TopicPreferences"] = capo_sesv2.types.topic_preference_list.serialize_json(
            value["topic_preferences"]
        )
    if "topic_default_preferences" in value:
        import capo_sesv2.types.topic_preference_list

        out["TopicDefaultPreferences"] = (
            capo_sesv2.types.topic_preference_list.serialize_json(
                value["topic_default_preferences"]
            )
        )
    out["UnsubscribeAll"] = value.get("unsubscribe_all", False)
    if "attributes_data" in value:
        out["AttributesData"] = value["attributes_data"]
    if "created_timestamp" in value:
        import capo_sesv2.types.timestamp

        out["CreatedTimestamp"] = capo_sesv2.types.timestamp.serialize_json(
            value["created_timestamp"]
        )
    if "last_updated_timestamp" in value:
        import capo_sesv2.types.timestamp

        out["LastUpdatedTimestamp"] = capo_sesv2.types.timestamp.serialize_json(
            value["last_updated_timestamp"]
        )
    if "contact_expiry_time" in value:
        import capo_sesv2.types.timestamp

        out["ContactExpiryTime"] = capo_sesv2.types.timestamp.serialize_json(
            value["contact_expiry_time"]
        )
    if "default_subscription_status" in value:
        import capo_sesv2.types.default_contact_subscription_status

        out["DefaultSubscriptionStatus"] = (
            capo_sesv2.types.default_contact_subscription_status.serialize_json(
                value["default_subscription_status"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetContactResponse:
    out: GetContactResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactListName") is not None:
        out["contact_list_name"] = data["ContactListName"]
    if data.get("EmailAddress") is not None:
        out["email_address"] = data["EmailAddress"]
    if data.get("TopicPreferences") is not None:
        import capo_sesv2.types.topic_preference_list

        out["topic_preferences"] = (
            capo_sesv2.types.topic_preference_list.deserialize_json(
                data["TopicPreferences"]
            )
        )
    if data.get("TopicDefaultPreferences") is not None:
        import capo_sesv2.types.topic_preference_list

        out["topic_default_preferences"] = (
            capo_sesv2.types.topic_preference_list.deserialize_json(
                data["TopicDefaultPreferences"]
            )
        )
    if data.get("UnsubscribeAll") is not None:
        out["unsubscribe_all"] = data["UnsubscribeAll"]
    else:
        out["unsubscribe_all"] = False
    if data.get("AttributesData") is not None:
        out["attributes_data"] = data["AttributesData"]
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp.deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp.deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    if data.get("ContactExpiryTime") is not None:
        import capo_sesv2.types.timestamp

        out["contact_expiry_time"] = capo_sesv2.types.timestamp.deserialize_json(
            data["ContactExpiryTime"]
        )
    if data.get("DefaultSubscriptionStatus") is not None:
        import capo_sesv2.types.default_contact_subscription_status

        out["default_subscription_status"] = (
            capo_sesv2.types.default_contact_subscription_status.deserialize_json(
                data["DefaultSubscriptionStatus"]
            )
        )
    return out


def redact_sensitive(value: GetContactResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attributes_data" in value:
        out["attributes_data"] = "*** Sensitive Data Redacted ***"
    return out
