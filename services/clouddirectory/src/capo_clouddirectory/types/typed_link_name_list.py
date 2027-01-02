"""Generated from Smithy shape ``com.amazonaws.clouddirectory#TypedLinkNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.typed_link_name

TypedLinkNameList: TypeAlias = list[
    "capo_clouddirectory.types.typed_link_name.TypedLinkName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TypedLinkNameList:
    return [item for item in data if item is not None]
