"""Generated from Smithy shape ``com.amazonaws.datazone#ResourceTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.resource_tag

ResourceTags: TypeAlias = list["capo_datazone.types.resource_tag.ResourceTag"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceTags:
    import capo_datazone.types.resource_tag

    out: ResourceTags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.resource_tag._deserialize_json(item))
    return out
