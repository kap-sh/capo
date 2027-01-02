"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#IpSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.ip_set

IpSets: TypeAlias = list["capo_global_accelerator.types.ip_set.IpSet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IpSets:
    import capo_global_accelerator.types.ip_set

    out: IpSets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_global_accelerator.types.ip_set._deserialize_aws_json_1_1(item))
    return out
