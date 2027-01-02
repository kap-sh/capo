"""Generated from Smithy shape ``com.amazonaws.supplychain#InstanceStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supplychain.types.instance_state

InstanceStateList: TypeAlias = list[
    "capo_supplychain.types.instance_state.InstanceState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceStateList) -> list:
    import capo_supplychain.types.instance_state

    out: list = []
    for item in value:
        out.append(capo_supplychain.types.instance_state._serialize_json(item))
    return out
