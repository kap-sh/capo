"""Generated from Smithy shape ``com.amazonaws.directconnect#BGPPeerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.bgp_peer

BGPPeerList: TypeAlias = list["capo_direct_connect.types.bgp_peer.BGPPeer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BGPPeerList:
    import capo_direct_connect.types.bgp_peer

    out: BGPPeerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.bgp_peer._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BGPPeerList:
    import capo_direct_connect.types.bgp_peer

    out: BGPPeerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.bgp_peer._deserialize_cbor(item))
    return out
