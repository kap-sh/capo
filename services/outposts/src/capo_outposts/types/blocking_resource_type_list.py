"""Generated from Smithy shape ``com.amazonaws.outposts#BlockingResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.blocking_resource_type

BlockingResourceTypeList: TypeAlias = list[
    "capo_outposts.types.blocking_resource_type.BlockingResourceType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BlockingResourceTypeList:
    import capo_outposts.types.blocking_resource_type

    out: BlockingResourceTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.blocking_resource_type._deserialize_json(item))
    return out
