"""Generated from Smithy shape ``com.amazonaws.outposts#BlockingInstancesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.blocking_instance

BlockingInstancesList: TypeAlias = list[
    "capo_outposts.types.blocking_instance.BlockingInstance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BlockingInstancesList:
    import capo_outposts.types.blocking_instance

    out: BlockingInstancesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.blocking_instance._deserialize_json(item))
    return out
