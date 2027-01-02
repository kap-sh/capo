"""Generated from Smithy shape ``com.amazonaws.tnb#ListSolNetworkPackageResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_tnb.types.list_sol_network_package_info

ListSolNetworkPackageResources: TypeAlias = list[
    "capo_tnb.types.list_sol_network_package_info.ListSolNetworkPackageInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSolNetworkPackageResources:
    import capo_tnb.types.list_sol_network_package_info

    out: ListSolNetworkPackageResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_tnb.types.list_sol_network_package_info._deserialize_json(item))
    return out
