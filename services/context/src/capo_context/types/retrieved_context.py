"""Generated from Smithy shape ``com.amazonaws.context#RetrievedContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.edge_identifier
    import capo_context.types.entity_summary
    import capo_context.types.generic_node_id
    import capo_context.types.metadata
    import capo_context.types.retrieved_context_content
    import capo_context.types.retrieved_context_entity_type
    import capo_context.types.retrieved_document_id


class RetrievedContext(TypedDict, closed=True):
    node_id: NotRequired["capo_context.types.generic_node_id.GenericNodeId"]
    """<p>Identifier of the node. Set when this result is a node (one of nodeId, edgeId, or documentId).</p>"""
    edge_id: NotRequired["capo_context.types.edge_identifier.EdgeIdentifier"]
    """<p>Identifier of the edge. Set when this result is an edge (one of nodeId, edgeId, or documentId).</p>"""
    document_id: NotRequired[
        "capo_context.types.retrieved_document_id.RetrievedDocumentId"
    ]
    """<p>Identifier of the document. Set when this result is a document (one of nodeId, edgeId, or documentId).</p>"""
    entity_type: (
        "capo_context.types.retrieved_context_entity_type.RetrievedContextEntityType"
    )
    """<p>Specifies whether this result is a node, an edge, or a document. Valid values:</p> <ul> <li> <p> <code>NODE</code> - The result is a node.</p> </li> <li> <p> <code>EDGE</code> - The result is an edge.</p> </li> <li> <p> <code>DOCUMENT</code> - The result is a document.</p> </li> </ul>"""
    summary: NotRequired["capo_context.types.entity_summary.EntitySummary"]
    """<p>Human-readable description or summary of the entity.</p>"""
    content: NotRequired[
        "capo_context.types.retrieved_context_content.RetrievedContextContent"
    ]
    """<p>The retrieved content of the entity.</p>"""
    properties: NotRequired["capo_context.types.metadata.Metadata"]
    """<p>Arbitrary key-value properties stored on the entity.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RetrievedContext) -> dict:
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
    import capo_context.types.retrieved_context_entity_type

    out["entityType"] = capo_context.types.retrieved_context_entity_type.serialize_cbor(
        value["entity_type"]
    )
    if "summary" in value:
        out["summary"] = value["summary"]
    if "content" in value:
        import capo_context.types.retrieved_context_content

        out["content"] = capo_context.types.retrieved_context_content.serialize_cbor(
            value["content"]
        )
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata.serialize_cbor(
            value["properties"]
        )
    return out


def deserialize_cbor(data: dict) -> RetrievedContext:
    out: RetrievedContext = {}  # type: ignore[typeddict-item]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("edgeId") is not None:
        import capo_context.types.edge_identifier

        out["edge_id"] = capo_context.types.edge_identifier.deserialize_cbor(
            data["edgeId"]
        )
    if data.get("documentId") is not None:
        out["document_id"] = data["documentId"]
    if data.get("entityType") is not None:
        import capo_context.types.retrieved_context_entity_type

        out["entity_type"] = (
            capo_context.types.retrieved_context_entity_type.deserialize_cbor(
                data["entityType"]
            )
        )
    else:
        import typing

        out["entity_type"] = typing.cast(
            "capo_context.types.retrieved_context_entity_type.RetrievedContextEntityType",
            "",
        )
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("content") is not None:
        import capo_context.types.retrieved_context_content

        out["content"] = capo_context.types.retrieved_context_content.deserialize_cbor(
            data["content"]
        )
    if data.get("properties") is not None:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata.deserialize_cbor(
            data["properties"]
        )
    return out


def redact_sensitive(value: RetrievedContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "summary" in value:
        out["summary"] = "*** Sensitive Data Redacted ***"
    if "content" in value:
        import capo_context.types.retrieved_context_content

        out["content"] = capo_context.types.retrieved_context_content.redact_sensitive(
            value["content"]
        )
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata.redact_sensitive(
            value["properties"]
        )
    return out
