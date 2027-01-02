"""Generated from Smithy shape ``com.amazonaws.route53profiles#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53profiles.types.tag

TagList: TypeAlias = list["capo_route53profiles.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_route53profiles.types.tag

    out: list = []
    for item in value:
        out.append(capo_route53profiles.types.tag._serialize_json(item))
    return out
