"""Generated from Smithy shape ``com.amazonaws.outposts#EC2CapacityListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.ec2_capacity

EC2CapacityListDefinition: TypeAlias = list[
    "capo_outposts.types.ec2_capacity.EC2Capacity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EC2CapacityListDefinition:
    import capo_outposts.types.ec2_capacity

    out: EC2CapacityListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.ec2_capacity._deserialize_json(item))
    return out
