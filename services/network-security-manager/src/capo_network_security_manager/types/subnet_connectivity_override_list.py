"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#SubnetConnectivityOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.subnet_connectivity_override

SubnetConnectivityOverrideList: TypeAlias = list[
    "capo_network_security_manager.types.subnet_connectivity_override.SubnetConnectivityOverride"
]


# --- restJson1 ser/de ---
def serialize_json(value: SubnetConnectivityOverrideList) -> list:
    import capo_network_security_manager.types.subnet_connectivity_override

    out: list = []
    for item in value:
        out.append(
            capo_network_security_manager.types.subnet_connectivity_override.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> SubnetConnectivityOverrideList:
    import capo_network_security_manager.types.subnet_connectivity_override

    out: SubnetConnectivityOverrideList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.subnet_connectivity_override.deserialize_json(
                item
            )
        )
    return out
