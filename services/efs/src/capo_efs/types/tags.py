"""Generated from Smithy shape ``com.amazonaws.efs#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.tag

Tags: TypeAlias = list["capo_efs.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: Tags) -> list:
    import capo_efs.types.tag

    out: list = []
    for item in value:
        out.append(capo_efs.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Tags:
    import capo_efs.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_efs.types.tag._deserialize_json(item))
    return out
