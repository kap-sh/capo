"""Generated from Smithy shape ``com.amazonaws.devopsguru#TagHealths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.tag_health

TagHealths: TypeAlias = list["capo_devops_guru.types.tag_health.TagHealth"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TagHealths:
    import capo_devops_guru.types.tag_health

    out: TagHealths = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.tag_health._deserialize_json(item))
    return out
