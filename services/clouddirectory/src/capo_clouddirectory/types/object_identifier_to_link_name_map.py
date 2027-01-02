"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ObjectIdentifierToLinkNameMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_identifier

ObjectIdentifierToLinkNameMap: TypeAlias = dict[
    "capo_clouddirectory.types.object_identifier.ObjectIdentifier",
    "capo_clouddirectory.types.link_name.LinkName",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ObjectIdentifierToLinkNameMap:
    out: ObjectIdentifierToLinkNameMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
