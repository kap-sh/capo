"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerBgpConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_bgp_configuration

ConnectPeerBgpConfigurationList: TypeAlias = list[
    "capo_networkmanager.types.connect_peer_bgp_configuration.ConnectPeerBgpConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectPeerBgpConfigurationList:
    import capo_networkmanager.types.connect_peer_bgp_configuration

    out: ConnectPeerBgpConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.connect_peer_bgp_configuration._deserialize_json(
                item
            )
        )
    return out
