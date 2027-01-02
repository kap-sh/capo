"""Generated from Smithy shape ``com.amazonaws.connect#ContactStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_state

ContactStates: TypeAlias = list["capo_connect.types.contact_state.ContactState"]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactStates) -> list:
    import capo_connect.types.contact_state

    out: list = []
    for item in value:
        out.append(capo_connect.types.contact_state._serialize_json(item))
    return out
