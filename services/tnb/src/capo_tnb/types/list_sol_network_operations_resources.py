"""Generated from Smithy shape ``com.amazonaws.tnb#ListSolNetworkOperationsResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_tnb.types.list_sol_network_operations_info

ListSolNetworkOperationsResources: TypeAlias = list[
    "capo_tnb.types.list_sol_network_operations_info.ListSolNetworkOperationsInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSolNetworkOperationsResources:
    import capo_tnb.types.list_sol_network_operations_info

    out: ListSolNetworkOperationsResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_tnb.types.list_sol_network_operations_info._deserialize_json(item)
        )
    return out
