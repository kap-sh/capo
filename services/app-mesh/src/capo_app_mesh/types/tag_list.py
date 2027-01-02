"""Generated from Smithy shape ``com.amazonaws.appmesh#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.tag_ref

TagList: TypeAlias = list["capo_app_mesh.types.tag_ref.TagRef"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_app_mesh.types.tag_ref

    out: list = []
    for item in value:
        out.append(capo_app_mesh.types.tag_ref._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TagList:
    import capo_app_mesh.types.tag_ref

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.tag_ref._deserialize_json(item))
    return out
