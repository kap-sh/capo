"""Generated from Smithy shape ``com.amazonaws.notificationscontacts#EmailContacts``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_notificationscontacts.types.email_contact

EmailContacts: TypeAlias = list[
    "capo_notificationscontacts.types.email_contact.EmailContact"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EmailContacts:
    import capo_notificationscontacts.types.email_contact

    out: EmailContacts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notificationscontacts.types.email_contact._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: EmailContacts) -> list[Any]:
    import capo_notificationscontacts.types.email_contact

    return [
        capo_notificationscontacts.types.email_contact._redact_sensitive(item)
        for item in value
    ]
