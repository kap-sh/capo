"""Generated from Smithy shape ``com.amazonaws.medialive#CreateNodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_node_interface_mapping_create_request
    import capo_medialive.types.__string
    import capo_medialive.types.node_role
    import capo_medialive.types.tags


class CreateNodeRequest(TypedDict, closed=True):
    cluster_id: "capo_medialive.types.__string.__string"
    """The ID of the cluster."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The user-specified name of the Node to be created."""
    node_interface_mappings: NotRequired[
        "capo_medialive.types.__list_of_node_interface_mapping_create_request.__listOfNodeInterfaceMappingCreateRequest"
    ]
    """Documentation update needed"""
    request_id: NotRequired["capo_medialive.types.__string.__string"]
    """An ID that you assign to a create request. This ID ensures idempotency when creating resources."""
    role: NotRequired["capo_medialive.types.node_role.NodeRole"]
    """The initial role of the Node in the Cluster. ACTIVE means the Node is available for encoding. BACKUP means the Node is a redundant Node and might get used if an ACTIVE Node fails."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateNodeRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "node_interface_mappings" in value:
        import capo_medialive.types.__list_of_node_interface_mapping_create_request

        out["nodeInterfaceMappings"] = (
            capo_medialive.types.__list_of_node_interface_mapping_create_request._serialize_json(
                value["node_interface_mappings"]
            )
        )
    if "request_id" in value:
        out["requestId"] = value["request_id"]
    if "role" in value:
        import capo_medialive.types.node_role

        out["role"] = capo_medialive.types.node_role._serialize_json(value["role"])
    if "tags" in value:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._serialize_json(value["tags"])
    return out
