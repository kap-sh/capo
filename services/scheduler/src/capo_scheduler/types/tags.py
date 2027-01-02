"""Generated from Smithy shape ``com.amazonaws.scheduler#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_scheduler.types.tag_map

Tags: TypeAlias = list["capo_scheduler.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _serialize_json(value: Tags) -> list:
    import capo_scheduler.types.tag_map

    out: list = []
    for item in value:
        out.append(capo_scheduler.types.tag_map._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Tags:
    import capo_scheduler.types.tag_map

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_scheduler.types.tag_map._deserialize_json(item))
    return out
