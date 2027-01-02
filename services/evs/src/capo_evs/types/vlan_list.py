"""Generated from Smithy shape ``com.amazonaws.evs#VlanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.vlan

VlanList: TypeAlias = list["capo_evs.types.vlan.Vlan"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VlanList:
    import capo_evs.types.vlan

    out: VlanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.vlan._deserialize_aws_json_1_0(item))
    return out
