"""Generated from Smithy shape ``com.amazonaws.outposts#InstanceFamilies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.instance_family_name

InstanceFamilies: TypeAlias = list[
    "capo_outposts.types.instance_family_name.InstanceFamilyName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceFamilies:
    return [item for item in data if item is not None]
