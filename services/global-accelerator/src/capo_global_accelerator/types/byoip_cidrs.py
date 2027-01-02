"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ByoipCidrs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.byoip_cidr

ByoipCidrs: TypeAlias = list["capo_global_accelerator.types.byoip_cidr.ByoipCidr"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ByoipCidrs:
    import capo_global_accelerator.types.byoip_cidr

    out: ByoipCidrs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.byoip_cidr._deserialize_aws_json_1_1(item)
        )
    return out
