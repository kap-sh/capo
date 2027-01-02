"""Generated from Smithy shape ``com.amazonaws.guardduty#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.tag

Tags: TypeAlias = list["capo_guardduty.types.tag.Tag"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Tags:
    import capo_guardduty.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.tag._deserialize_json(item))
    return out
