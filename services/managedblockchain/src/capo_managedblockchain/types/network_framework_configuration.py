"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NetworkFrameworkConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.network_fabric_configuration


class NetworkFrameworkConfiguration(TypedDict, closed=True):
    fabric: NotRequired[
        "capo_managedblockchain.types.network_fabric_configuration.NetworkFabricConfiguration"
    ]
    """<p> Hyperledger Fabric configuration properties for a Managed Blockchain network that uses Hyperledger Fabric. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkFrameworkConfiguration) -> dict:
    out: dict = {}
    if "fabric" in value:
        import capo_managedblockchain.types.network_fabric_configuration

        out["Fabric"] = (
            capo_managedblockchain.types.network_fabric_configuration._serialize_json(
                value["fabric"]
            )
        )
    return out
