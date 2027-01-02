"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkFunctionGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_function_group

NetworkFunctionGroupList: TypeAlias = list[
    "capo_networkmanager.types.network_function_group.NetworkFunctionGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkFunctionGroupList:
    import capo_networkmanager.types.network_function_group

    out: NetworkFunctionGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.network_function_group._deserialize_json(item)
        )
    return out
