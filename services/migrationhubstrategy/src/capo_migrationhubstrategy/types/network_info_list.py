"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#NetworkInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.network_info

NetworkInfoList: TypeAlias = list[
    "capo_migrationhubstrategy.types.network_info.NetworkInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkInfoList:
    import capo_migrationhubstrategy.types.network_info

    out: NetworkInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_migrationhubstrategy.types.network_info._deserialize_json(item))
    return out
