"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NodeFabricLogPublishingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.log_configurations


class NodeFabricLogPublishingConfiguration(TypedDict, closed=True):
    chaincode_logs: NotRequired[
        "capo_managedblockchain.types.log_configurations.LogConfigurations"
    ]
    """<p>Configuration properties for logging events associated with chaincode execution on a peer node. Chaincode logs contain the results of instantiating, invoking, and querying the chaincode. A peer can run multiple instances of chaincode. When enabled, a log stream is created for all chaincodes, with an individual log stream for each chaincode.</p>"""
    peer_logs: NotRequired[
        "capo_managedblockchain.types.log_configurations.LogConfigurations"
    ]
    """<p>Configuration properties for a peer node log. Peer node logs contain messages generated when your client submits transaction proposals to peer nodes, requests to join channels, enrolls an admin peer, and lists the chaincode instances on a peer node. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeFabricLogPublishingConfiguration) -> dict:
    out: dict = {}
    if "chaincode_logs" in value:
        import capo_managedblockchain.types.log_configurations

        out["ChaincodeLogs"] = (
            capo_managedblockchain.types.log_configurations._serialize_json(
                value["chaincode_logs"]
            )
        )
    if "peer_logs" in value:
        import capo_managedblockchain.types.log_configurations

        out["PeerLogs"] = (
            capo_managedblockchain.types.log_configurations._serialize_json(
                value["peer_logs"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NodeFabricLogPublishingConfiguration:
    out: NodeFabricLogPublishingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ChaincodeLogs") is not None:
        import capo_managedblockchain.types.log_configurations

        out["chaincode_logs"] = (
            capo_managedblockchain.types.log_configurations._deserialize_json(
                data["ChaincodeLogs"]
            )
        )
    if data.get("PeerLogs") is not None:
        import capo_managedblockchain.types.log_configurations

        out["peer_logs"] = (
            capo_managedblockchain.types.log_configurations._deserialize_json(
                data["PeerLogs"]
            )
        )
    return out
