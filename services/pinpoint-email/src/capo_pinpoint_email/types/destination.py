"""Generated from Smithy shape ``com.amazonaws.pinpointemail#Destination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.email_address_list


class Destination(TypedDict, closed=True):
    to_addresses: NotRequired[
        "capo_pinpoint_email.types.email_address_list.EmailAddressList"
    ]
    """<p>An array that contains the email addresses of the "To" recipients for the email.</p>"""
    cc_addresses: NotRequired[
        "capo_pinpoint_email.types.email_address_list.EmailAddressList"
    ]
    """<p>An array that contains the email addresses of the "CC" (carbon copy) recipients for the email.</p>"""
    bcc_addresses: NotRequired[
        "capo_pinpoint_email.types.email_address_list.EmailAddressList"
    ]
    """<p>An array that contains the email addresses of the "BCC" (blind carbon copy) recipients for the email.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Destination) -> dict:
    out: dict = {}
    if "to_addresses" in value:
        import capo_pinpoint_email.types.email_address_list

        out["ToAddresses"] = (
            capo_pinpoint_email.types.email_address_list._serialize_json(
                value["to_addresses"]
            )
        )
    if "cc_addresses" in value:
        import capo_pinpoint_email.types.email_address_list

        out["CcAddresses"] = (
            capo_pinpoint_email.types.email_address_list._serialize_json(
                value["cc_addresses"]
            )
        )
    if "bcc_addresses" in value:
        import capo_pinpoint_email.types.email_address_list

        out["BccAddresses"] = (
            capo_pinpoint_email.types.email_address_list._serialize_json(
                value["bcc_addresses"]
            )
        )
    return out
