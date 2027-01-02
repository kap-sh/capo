"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ObjectIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier

ObjectIdentifierList: TypeAlias = list[
    "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ObjectIdentifierList:
    return [item for item in data if item is not None]
