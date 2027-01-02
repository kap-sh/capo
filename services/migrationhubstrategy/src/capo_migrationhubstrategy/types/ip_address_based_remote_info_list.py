"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#IPAddressBasedRemoteInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.ip_address_based_remote_info

IPAddressBasedRemoteInfoList: TypeAlias = list[
    "capo_migrationhubstrategy.types.ip_address_based_remote_info.IPAddressBasedRemoteInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IPAddressBasedRemoteInfoList:
    import capo_migrationhubstrategy.types.ip_address_based_remote_info

    out: IPAddressBasedRemoteInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.ip_address_based_remote_info._deserialize_json(
                item
            )
        )
    return out
