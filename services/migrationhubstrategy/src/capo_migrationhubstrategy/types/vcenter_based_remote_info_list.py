"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#VcenterBasedRemoteInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.vcenter_based_remote_info

VcenterBasedRemoteInfoList: TypeAlias = list[
    "capo_migrationhubstrategy.types.vcenter_based_remote_info.VcenterBasedRemoteInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VcenterBasedRemoteInfoList:
    import capo_migrationhubstrategy.types.vcenter_based_remote_info

    out: VcenterBasedRemoteInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.vcenter_based_remote_info._deserialize_json(
                item
            )
        )
    return out
