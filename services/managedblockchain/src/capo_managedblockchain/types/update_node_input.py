"""Generated from Smithy shape ``com.amazonaws.managedblockchain#UpdateNodeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.node_log_publishing_configuration
    import capo_managedblockchain.types.resource_id_string


class UpdateNodeInput(TypedDict, closed=True):
    network_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the network that the node is on.</p>"""
    member_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier of the member that owns the node.</p> <p>Applies only to Hyperledger Fabric.</p>"""
    node_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the node.</p>"""
    log_publishing_configuration: NotRequired[
        "capo_managedblockchain.types.node_log_publishing_configuration.NodeLogPublishingConfiguration"
    ]
    """<p>Configuration properties for publishing to Amazon CloudWatch Logs.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateNodeInput) -> dict:
    out: dict = {}
    if "member_id" in value:
        out["MemberId"] = value["member_id"]
    if "log_publishing_configuration" in value:
        import capo_managedblockchain.types.node_log_publishing_configuration

        out["LogPublishingConfiguration"] = (
            capo_managedblockchain.types.node_log_publishing_configuration.serialize_json(
                value["log_publishing_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateNodeInput:
    out: UpdateNodeInput = {}  # type: ignore[typeddict-item]
    if data.get("NetworkId") is not None:
        out["network_id"] = data["NetworkId"]
    else:
        out["network_id"] = ""
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    else:
        out["node_id"] = ""
    if data.get("LogPublishingConfiguration") is not None:
        import capo_managedblockchain.types.node_log_publishing_configuration

        out["log_publishing_configuration"] = (
            capo_managedblockchain.types.node_log_publishing_configuration.deserialize_json(
                data["LogPublishingConfiguration"]
            )
        )
    return out
