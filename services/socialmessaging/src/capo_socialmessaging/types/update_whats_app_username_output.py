"""Generated from Smithy shape ``com.amazonaws.socialmessaging#UpdateWhatsAppUsernameOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_whats_app_username_status


class UpdateWhatsAppUsernameOutput(TypedDict, closed=True):
    status: NotRequired[
        "capo_socialmessaging.types.meta_whats_app_username_status.MetaWhatsAppUsernameStatus"
    ]
    """<p>The status of the username. Valid values are <code>approved</code>, when WhatsApp users can see the username, and <code>reserved</code>, when the username is held for the phone number but not yet visible.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateWhatsAppUsernameOutput) -> dict:
    out: dict = {}
    if "status" in value:
        out["status"] = value["status"]
    return out


def deserialize_json(data: dict) -> UpdateWhatsAppUsernameOutput:
    out: UpdateWhatsAppUsernameOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
