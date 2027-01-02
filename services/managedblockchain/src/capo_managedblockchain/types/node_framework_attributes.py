"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NodeFrameworkAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.node_ethereum_attributes
    import capo_managedblockchain.types.node_fabric_attributes


class NodeFrameworkAttributes(TypedDict, closed=True):
    fabric: NotRequired[
        "capo_managedblockchain.types.node_fabric_attributes.NodeFabricAttributes"
    ]
    """<p>Attributes of Hyperledger Fabric for a peer node on a Managed Blockchain network that uses Hyperledger Fabric.</p>"""
    ethereum: NotRequired[
        "capo_managedblockchain.types.node_ethereum_attributes.NodeEthereumAttributes"
    ]
    """<p>Attributes of Ethereum for a node on a Managed Blockchain network that uses Ethereum. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodeFrameworkAttributes:
    out: NodeFrameworkAttributes = {}  # type: ignore[typeddict-item]
    if data.get("Fabric") is not None:
        import capo_managedblockchain.types.node_fabric_attributes

        out["fabric"] = (
            capo_managedblockchain.types.node_fabric_attributes._deserialize_json(
                data["Fabric"]
            )
        )
    if data.get("Ethereum") is not None:
        import capo_managedblockchain.types.node_ethereum_attributes

        out["ethereum"] = (
            capo_managedblockchain.types.node_ethereum_attributes._deserialize_json(
                data["Ethereum"]
            )
        )
    return out
