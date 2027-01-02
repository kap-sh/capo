"""Generated from Smithy shape ``com.amazonaws.outposts#InstanceTypeListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.instance_type_item

InstanceTypeListDefinition: TypeAlias = list[
    "capo_outposts.types.instance_type_item.InstanceTypeItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceTypeListDefinition:
    import capo_outposts.types.instance_type_item

    out: InstanceTypeListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.instance_type_item._deserialize_json(item))
    return out
