"""Generated from Smithy shape ``com.amazonaws.opensearch#NodeToNodeEncryptionOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.node_to_node_encryption_options
    import capo_opensearch.types.option_status


class NodeToNodeEncryptionOptionsStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.node_to_node_encryption_options.NodeToNodeEncryptionOptions"
    """<p>The node-to-node encryption options for the specified domain.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of the node-to-node encryption options for the specified domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodeToNodeEncryptionOptionsStatus:
    out: NodeToNodeEncryptionOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.node_to_node_encryption_options

        out["options"] = (
            capo_opensearch.types.node_to_node_encryption_options._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("NodeToNodeEncryptionOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("NodeToNodeEncryptionOptionsStatus.status required")
    return out
