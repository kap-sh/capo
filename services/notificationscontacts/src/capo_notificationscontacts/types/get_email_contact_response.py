"""Generated from Smithy shape ``com.amazonaws.notificationscontacts#GetEmailContactResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_notificationscontacts.errors import DeserializationError

if TYPE_CHECKING:
    import capo_notificationscontacts.types.email_contact


class GetEmailContactResponse(TypedDict, closed=True):
    email_contact: "capo_notificationscontacts.types.email_contact.EmailContact"
    """<p>The email contact for the provided email address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEmailContactResponse:
    out: GetEmailContactResponse = {}  # type: ignore[typeddict-item]
    if data.get("emailContact") is not None:
        import capo_notificationscontacts.types.email_contact

        out["email_contact"] = (
            capo_notificationscontacts.types.email_contact._deserialize_json(
                data["emailContact"]
            )
        )
    else:
        raise DeserializationError("GetEmailContactResponse.email_contact required")
    return out


def _redact_sensitive(value: GetEmailContactResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "email_contact" in value:
        import capo_notificationscontacts.types.email_contact

        out["email_contact"] = (
            capo_notificationscontacts.types.email_contact._redact_sensitive(
                value["email_contact"]
            )
        )
    return out
