"""Generated from Smithy shape ``com.amazonaws.s3outposts#Outposts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3outposts.types.outpost

Outposts: TypeAlias = list["capo_s3outposts.types.outpost.Outpost"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Outposts:
    import capo_s3outposts.types.outpost

    out: Outposts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3outposts.types.outpost._deserialize_json(item))
    return out
