"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NodeLogPublishingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.node_fabric_log_publishing_configuration


class NodeLogPublishingConfiguration(TypedDict, closed=True):
    fabric: NotRequired[
        "capo_managedblockchain.types.node_fabric_log_publishing_configuration.NodeFabricLogPublishingConfiguration"
    ]
    """<p>Configuration properties for logging events associated with a node that is owned by a member of a Managed Blockchain network using the Hyperledger Fabric framework.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeLogPublishingConfiguration) -> dict:
    out: dict = {}
    if "fabric" in value:
        import capo_managedblockchain.types.node_fabric_log_publishing_configuration

        out["Fabric"] = (
            capo_managedblockchain.types.node_fabric_log_publishing_configuration._serialize_json(
                value["fabric"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NodeLogPublishingConfiguration:
    out: NodeLogPublishingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Fabric") is not None:
        import capo_managedblockchain.types.node_fabric_log_publishing_configuration

        out["fabric"] = (
            capo_managedblockchain.types.node_fabric_log_publishing_configuration._deserialize_json(
                data["Fabric"]
            )
        )
    return out
