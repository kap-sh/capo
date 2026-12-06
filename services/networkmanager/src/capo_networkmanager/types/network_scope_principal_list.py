"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopePrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_principal

NetworkScopePrincipalList: TypeAlias = list[
    "capo_networkmanager.types.network_scope_principal.NetworkScopePrincipal"
]


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopePrincipalList) -> list:
    import capo_networkmanager.types.network_scope_principal

    out: list = []
    for item in value:
        out.append(
            capo_networkmanager.types.network_scope_principal.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> NetworkScopePrincipalList:
    import capo_networkmanager.types.network_scope_principal

    out: NetworkScopePrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.network_scope_principal.deserialize_json(item)
        )
    return out
