"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateContactRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.attributes_data
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.default_contact_subscription_status
    import capo_sesv2.types.email_address
    import capo_sesv2.types.topic_preference_list
    import capo_sesv2.types.unsubscribe_all


class CreateContactRequest(TypedDict, closed=True):
    contact_list_name: "capo_sesv2.types.contact_list_name.ContactListName"
    """<p>The name of the contact list to which the contact should be added.</p>"""
    email_address: "capo_sesv2.types.email_address.EmailAddress"
    """<p>The contact's email address.</p>"""
    topic_preferences: NotRequired[
        "capo_sesv2.types.topic_preference_list.TopicPreferenceList"
    ]
    """<p>The contact's preferences for being opted-in to or opted-out of topics.</p>"""
    unsubscribe_all: NotRequired["capo_sesv2.types.unsubscribe_all.UnsubscribeAll"]
    """<p>A boolean value status noting if the contact is unsubscribed from all contact list topics.</p>"""
    attributes_data: NotRequired["capo_sesv2.types.attributes_data.AttributesData"]
    """<p>The attribute data attached to a contact. The value can have a maximum of 1,000 characters.</p> <p>If the contact list has a non-empty contact attributes schema, Amazon SES API v2 rejects the request with a <code>BadRequestException</code> and doesn't create the contact in any of the following cases:</p> <ul> <li> <p>The attribute data isn't a single JSON object. Amazon SES API v2 rejects duplicate keys.</p> </li> <li> <p>The attribute data has a key, at any nesting level, that isn't in the schema.</p> </li> <li> <p>A schema attribute's value isn't of its declared type. Attribute values can't be arrays. To store several values, use separate attributes.</p> </li> <li> <p>A nested schema attribute is sent as one dotted key, such as <code>{"address.city": "Seattle"}</code> instead of <code>{"address": {"city": "Seattle"}}</code>.</p> </li> </ul> <p>Schema attributes are optional, and a null value counts as an absent attribute.</p>"""
    default_subscription_status: NotRequired[
        "capo_sesv2.types.default_contact_subscription_status.DefaultContactSubscriptionStatus"
    ]
    """<p>The default subscription status of the contact. If you don't specify a value, the contact uses <code>INHERIT</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateContactRequest) -> dict:
    out: dict = {}
    out["EmailAddress"] = value["email_address"]
    if "topic_preferences" in value:
        import capo_sesv2.types.topic_preference_list

        out["TopicPreferences"] = capo_sesv2.types.topic_preference_list.serialize_json(
            value["topic_preferences"]
        )
    if "unsubscribe_all" in value:
        out["UnsubscribeAll"] = value["unsubscribe_all"]
    if "attributes_data" in value:
        out["AttributesData"] = value["attributes_data"]
    if "default_subscription_status" in value:
        import capo_sesv2.types.default_contact_subscription_status

        out["DefaultSubscriptionStatus"] = (
            capo_sesv2.types.default_contact_subscription_status.serialize_json(
                value["default_subscription_status"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateContactRequest:
    out: CreateContactRequest = {}  # type: ignore[typeddict-item]
    if data.get("ContactListName") is not None:
        out["contact_list_name"] = data["ContactListName"]
    else:
        out["contact_list_name"] = ""
    if data.get("EmailAddress") is not None:
        out["email_address"] = data["EmailAddress"]
    else:
        out["email_address"] = ""
    if data.get("TopicPreferences") is not None:
        import capo_sesv2.types.topic_preference_list

        out["topic_preferences"] = (
            capo_sesv2.types.topic_preference_list.deserialize_json(
                data["TopicPreferences"]
            )
        )
    if data.get("UnsubscribeAll") is not None:
        out["unsubscribe_all"] = data["UnsubscribeAll"]
    if data.get("AttributesData") is not None:
        out["attributes_data"] = data["AttributesData"]
    if data.get("DefaultSubscriptionStatus") is not None:
        import capo_sesv2.types.default_contact_subscription_status

        out["default_subscription_status"] = (
            capo_sesv2.types.default_contact_subscription_status.deserialize_json(
                data["DefaultSubscriptionStatus"]
            )
        )
    return out


def redact_sensitive(value: CreateContactRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attributes_data" in value:
        out["attributes_data"] = "*** Sensitive Data Redacted ***"
    return out
