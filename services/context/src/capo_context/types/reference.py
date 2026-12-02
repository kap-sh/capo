"""Generated from Smithy shape ``com.amazonaws.context#Reference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.edge_identifier
    import capo_context.types.generic_node_id
    import capo_context.types.retrieved_document_id


class Reference(TypedDict, closed=True):
    node_id: NotRequired["capo_context.types.generic_node_id.GenericNodeId"]
    """<p>Identifier of the referenced node. Set when the reference is a node.</p>"""
    edge_id: NotRequired["capo_context.types.edge_identifier.EdgeIdentifier"]
    """<p>Identifier of the referenced edge. Set when the reference is an edge.</p>"""
    document_id: NotRequired[
        "capo_context.types.retrieved_document_id.RetrievedDocumentId"
    ]
    """<p>Identifier of the referenced document. Set when the reference is a document.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Reference) -> dict:
    out: dict = {}
    if "node_id" in value:
        out["nodeId"] = value["node_id"]
    if "edge_id" in value:
        import capo_context.types.edge_identifier

        out["edgeId"] = capo_context.types.edge_identifier.serialize_cbor(
            value["edge_id"]
        )
    if "document_id" in value:
        out["documentId"] = value["document_id"]
    return out


def deserialize_cbor(data: dict) -> Reference:
    out: Reference = {}  # type: ignore[typeddict-item]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("edgeId") is not None:
        import capo_context.types.edge_identifier

        out["edge_id"] = capo_context.types.edge_identifier.deserialize_cbor(
            data["edgeId"]
        )
    if data.get("documentId") is not None:
        out["document_id"] = data["documentId"]
    return out
