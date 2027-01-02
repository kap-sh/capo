"""Generated from Smithy shape ``com.amazonaws.groundstation#ContactList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.contact_data

ContactList: TypeAlias = list["capo_groundstation.types.contact_data.ContactData"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactList:
    import capo_groundstation.types.contact_data

    out: ContactList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.contact_data._deserialize_json(item))
    return out
