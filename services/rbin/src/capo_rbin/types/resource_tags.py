"""Generated from Smithy shape ``com.amazonaws.rbin#ResourceTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rbin.types.resource_tag

ResourceTags: TypeAlias = list["capo_rbin.types.resource_tag.ResourceTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTags) -> list:
    import capo_rbin.types.resource_tag

    out: list = []
    for item in value:
        out.append(capo_rbin.types.resource_tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourceTags:
    import capo_rbin.types.resource_tag

    out: ResourceTags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rbin.types.resource_tag._deserialize_json(item))
    return out
