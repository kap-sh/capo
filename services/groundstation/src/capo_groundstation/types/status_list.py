"""Generated from Smithy shape ``com.amazonaws.groundstation#StatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.contact_status

StatusList: TypeAlias = list["capo_groundstation.types.contact_status.ContactStatus"]


# --- restJson1 ser/de ---
def _serialize_json(value: StatusList) -> list:
    import capo_groundstation.types.contact_status

    out: list = []
    for item in value:
        out.append(capo_groundstation.types.contact_status._serialize_json(item))
    return out
