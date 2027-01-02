"""Generated from Smithy shape ``com.amazonaws.groundstation#ContactVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.contact_version

ContactVersionsList: TypeAlias = list[
    "capo_groundstation.types.contact_version.ContactVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactVersionsList:
    import capo_groundstation.types.contact_version

    out: ContactVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.contact_version._deserialize_json(item))
    return out
