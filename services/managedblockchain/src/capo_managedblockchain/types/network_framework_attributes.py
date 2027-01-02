"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NetworkFrameworkAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.network_ethereum_attributes
    import capo_managedblockchain.types.network_fabric_attributes


class NetworkFrameworkAttributes(TypedDict, closed=True):
    fabric: NotRequired[
        "capo_managedblockchain.types.network_fabric_attributes.NetworkFabricAttributes"
    ]
    """<p>Attributes of Hyperledger Fabric for a Managed Blockchain network that uses Hyperledger Fabric.</p>"""
    ethereum: NotRequired[
        "capo_managedblockchain.types.network_ethereum_attributes.NetworkEthereumAttributes"
    ]
    """<p>Attributes of an Ethereum network for Managed Blockchain resources participating in an Ethereum network. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkFrameworkAttributes:
    out: NetworkFrameworkAttributes = {}  # type: ignore[typeddict-item]
    if data.get("Fabric") is not None:
        import capo_managedblockchain.types.network_fabric_attributes

        out["fabric"] = (
            capo_managedblockchain.types.network_fabric_attributes._deserialize_json(
                data["Fabric"]
            )
        )
    if data.get("Ethereum") is not None:
        import capo_managedblockchain.types.network_ethereum_attributes

        out["ethereum"] = (
            capo_managedblockchain.types.network_ethereum_attributes._deserialize_json(
                data["Ethereum"]
            )
        )
    return out
