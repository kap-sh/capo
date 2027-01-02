"""Generated from Smithy shape ``com.amazonaws.outposts#DetailedInstanceTypeListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.detailed_instance_type_item

DetailedInstanceTypeListDefinition: TypeAlias = list[
    "capo_outposts.types.detailed_instance_type_item.DetailedInstanceTypeItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetailedInstanceTypeListDefinition:
    import capo_outposts.types.detailed_instance_type_item

    out: DetailedInstanceTypeListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_outposts.types.detailed_instance_type_item._deserialize_json(item)
        )
    return out
