"""Generated from Smithy shape ``com.amazonaws.devopsguru#TagCollections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.tag_collection

TagCollections: TypeAlias = list["capo_devops_guru.types.tag_collection.TagCollection"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagCollections) -> list:
    import capo_devops_guru.types.tag_collection

    out: list = []
    for item in value:
        out.append(capo_devops_guru.types.tag_collection._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TagCollections:
    import capo_devops_guru.types.tag_collection

    out: TagCollections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.tag_collection._deserialize_json(item))
    return out
