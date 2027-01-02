"""Generated from Smithy shape ``com.amazonaws.clouddirectory#LinkNameToObjectIdentifierMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_identifier

LinkNameToObjectIdentifierMap: TypeAlias = dict[
    "capo_clouddirectory.types.link_name.LinkName",
    "capo_clouddirectory.types.object_identifier.ObjectIdentifier",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LinkNameToObjectIdentifierMap:
    out: LinkNameToObjectIdentifierMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
