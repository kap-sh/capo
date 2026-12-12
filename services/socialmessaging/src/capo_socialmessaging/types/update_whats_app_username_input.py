"""Generated from Smithy shape ``com.amazonaws.socialmessaging#UpdateWhatsAppUsernameInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_whats_app_username
    import capo_socialmessaging.types.meta_whats_app_username_transfer_action
    import capo_socialmessaging.types.whats_app_phone_number_id


class UpdateWhatsAppUsernameInput(TypedDict, closed=True):
    origination_phone_number_id: (
        "capo_socialmessaging.types.whats_app_phone_number_id.WhatsAppPhoneNumberId"
    )
    """<p>The unique identifier of the phone number to set the username for. The phone number identifiers are formatted as <code>phone-number-id-01234567890123456789012345678901</code>. Use <code>GetLinkedWhatsAppBusinessAccount</code> to find a phone number's ID.</p>"""
    username: "capo_socialmessaging.types.meta_whats_app_username.MetaWhatsAppUsername"
    """<p>The username to adopt. A username is 3 to 35 characters long and can contain only lowercase letters (a-z), digits (0-9), periods (.), and underscores (_). It must contain at least one letter, can't start or end with a period or contain two consecutive periods, can't start with <code>www</code>, and can't end with a domain suffix such as <code>.com</code>.</p> <p>Usernames are compared without regard to case. Meta can reject a username that meets these rules. If a Facebook Page or Instagram account already uses the username, you must link your phone number to that account first.</p>"""
    transfer_action: NotRequired[
        "capo_socialmessaging.types.meta_whats_app_username_transfer_action.MetaWhatsAppUsernameTransferAction"
    ]
    """<p>What to do when another phone number in the same business portfolio already uses the username. Valid values are <code>none</code> and <code>force_transfer</code>. With <code>none</code>, the default, the request fails. With <code>force_transfer</code>, the username moves from the other phone number to this one.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateWhatsAppUsernameInput) -> dict:
    out: dict = {}
    out["originationPhoneNumberId"] = value["origination_phone_number_id"]
    out["username"] = value["username"]
    if "transfer_action" in value:
        out["transferAction"] = value["transfer_action"]
    return out


def deserialize_json(data: dict) -> UpdateWhatsAppUsernameInput:
    out: UpdateWhatsAppUsernameInput = {}  # type: ignore[typeddict-item]
    if data.get("originationPhoneNumberId") is not None:
        out["origination_phone_number_id"] = data["originationPhoneNumberId"]
    else:
        out["origination_phone_number_id"] = ""
    if data.get("username") is not None:
        out["username"] = data["username"]
    else:
        out["username"] = ""
    if data.get("transferAction") is not None:
        out["transfer_action"] = data["transferAction"]
    return out


def redact_sensitive(value: UpdateWhatsAppUsernameInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "username" in value:
        out["username"] = "*** Sensitive Data Redacted ***"
    return out
