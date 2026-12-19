"""Generated from Smithy shape ``com.amazonaws.sesv2#UpdateConfigurationSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_name
    import capo_sesv2.types.contact_list_options
    import capo_sesv2.types.message_security_options
    import capo_sesv2.types.tracking_options


class UpdateConfigurationSetRequest(TypedDict, closed=True):
    configuration_set_name: (
        "capo_sesv2.types.configuration_set_name.ConfigurationSetName"
    )
    """<p>The name of the configuration set to update.</p>"""
    message_security_options: NotRequired[
        "capo_sesv2.types.message_security_options.MessageSecurityOptions"
    ]
    """<p>The security options that apply to the MIME message itself for messages sent with the configuration set.</p>"""
    tracking_options: NotRequired["capo_sesv2.types.tracking_options.TrackingOptions"]
    """<p>The tracking options to update for the configuration set. Use the <code>MessageThreading</code> member to change the message threading options. You can specify only the message threading members that you want to change. Amazon SES API v2 does not change the members that you omit.</p> <p>To change the custom tracking domain, use <code>PutConfigurationSetTrackingOptions</code>.</p>"""
    contact_list_options: NotRequired[
        "capo_sesv2.types.contact_list_options.ContactListOptions"
    ]
    """<p>An object that contains the contact list, and optionally the topic, that Amazon SES applies to emails that you send using the configuration set. If you specify this value, it replaces the stored value. To stop applying a contact list or topic, specify <code>NoContactListOptions</code>.</p> <p>If the contact list or the topic that you specify doesn't exist, the request fails with a <code>NotFoundException</code>.</p> <p>When you specify a contact list, Amazon SES API v2 authorizes the request against both the configuration set and the contact list. Your IAM policy must allow <code>ses:UpdateConfigurationSet</code> on the contact list's ARN as well as on the configuration set's ARN. Otherwise, the request fails with an <code>AccessDeniedException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateConfigurationSetRequest) -> dict:
    out: dict = {}
    out["ConfigurationSetName"] = value["configuration_set_name"]
    if "message_security_options" in value:
        import capo_sesv2.types.message_security_options

        out["MessageSecurityOptions"] = (
            capo_sesv2.types.message_security_options.serialize_json(
                value["message_security_options"]
            )
        )
    if "tracking_options" in value:
        import capo_sesv2.types.tracking_options

        out["TrackingOptions"] = capo_sesv2.types.tracking_options.serialize_json(
            value["tracking_options"]
        )
    if "contact_list_options" in value:
        import capo_sesv2.types.contact_list_options

        out["ContactListOptions"] = (
            capo_sesv2.types.contact_list_options.serialize_json(
                value["contact_list_options"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateConfigurationSetRequest:
    out: UpdateConfigurationSetRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    else:
        out["configuration_set_name"] = ""
    if data.get("MessageSecurityOptions") is not None:
        import capo_sesv2.types.message_security_options

        out["message_security_options"] = (
            capo_sesv2.types.message_security_options.deserialize_json(
                data["MessageSecurityOptions"]
            )
        )
    if data.get("TrackingOptions") is not None:
        import capo_sesv2.types.tracking_options

        out["tracking_options"] = capo_sesv2.types.tracking_options.deserialize_json(
            data["TrackingOptions"]
        )
    if data.get("ContactListOptions") is not None:
        import capo_sesv2.types.contact_list_options

        out["contact_list_options"] = (
            capo_sesv2.types.contact_list_options.deserialize_json(
                data["ContactListOptions"]
            )
        )
    return out
