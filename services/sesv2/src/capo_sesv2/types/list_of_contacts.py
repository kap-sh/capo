"""Generated from Smithy shape ``com.amazonaws.sesv2#ListOfContacts``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact

ListOfContacts: TypeAlias = list["capo_sesv2.types.contact.Contact"]


# --- restJson1 ser/de ---
def serialize_json(value: ListOfContacts) -> list:
    import capo_sesv2.types.contact

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.contact.serialize_json(item))
    return out


def deserialize_json(data: list) -> ListOfContacts:
    import capo_sesv2.types.contact

    out: ListOfContacts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.contact.deserialize_json(item))
    return out


def redact_sensitive(value: ListOfContacts) -> list[Any]:
    import capo_sesv2.types.contact

    return [capo_sesv2.types.contact.redact_sensitive(item) for item in value]
