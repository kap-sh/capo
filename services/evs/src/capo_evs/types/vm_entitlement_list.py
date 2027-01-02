"""Generated from Smithy shape ``com.amazonaws.evs#VmEntitlementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.vm_entitlement

VmEntitlementList: TypeAlias = list["capo_evs.types.vm_entitlement.VmEntitlement"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VmEntitlementList:
    import capo_evs.types.vm_entitlement

    out: VmEntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.vm_entitlement._deserialize_aws_json_1_0(item))
    return out
