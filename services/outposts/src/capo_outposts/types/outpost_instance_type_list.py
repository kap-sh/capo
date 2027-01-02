"""Generated from Smithy shape ``com.amazonaws.outposts#OutpostInstanceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.outpost_instance_type

OutpostInstanceTypeList: TypeAlias = list[
    "capo_outposts.types.outpost_instance_type.OutpostInstanceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutpostInstanceTypeList) -> list:
    return list(value)
