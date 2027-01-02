"""Generated from Smithy shape ``com.amazonaws.sesv2#ListOfContactLists``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_list

ListOfContactLists: TypeAlias = list["capo_sesv2.types.contact_list.ContactList"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfContactLists:
    import capo_sesv2.types.contact_list

    out: ListOfContactLists = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.contact_list._deserialize_json(item))
    return out
