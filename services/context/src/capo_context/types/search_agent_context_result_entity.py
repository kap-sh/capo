"""Generated from Smithy shape ``com.amazonaws.context#SearchAgentContextResultEntity``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.edge_identifier
    import capo_context.types.entity_summary
    import capo_context.types.entity_type
    import capo_context.types.generic_node_id
    import capo_context.types.metadata
    import capo_context.types.score


class SearchAgentContextResultEntity(TypedDict, closed=True):
    node_id: NotRequired["capo_context.types.generic_node_id.GenericNodeId"]
    """<p>Identifier of the matched node. Set when this result is a node (at most one of nodeId or edgeId).</p>"""
    edge_id: NotRequired["capo_context.types.edge_identifier.EdgeIdentifier"]
    """<p>Identifier of the matched edge, set when this result is an edge (at most one of nodeId or edgeId). Edge search isn't supported, so AWS Context doesn't set this member. An edge document indexed by a custom ontology is returned with neither nodeId nor edgeId set.</p>"""
    entity_type: "capo_context.types.entity_type.EntityType"
    """<p>Specifies whether this result is a node or an edge. Valid values:</p> <ul> <li> <p> <code>NODE</code> - The result is a node. This is the only value that AWS Context returns.</p> </li> <li> <p> <code>EDGE</code> - The result is an edge.</p> </li> </ul>"""
    summary: NotRequired["capo_context.types.entity_summary.EntitySummary"]
    """<p>Human-readable description or summary of the entity.</p>"""
    score: "capo_context.types.score.Score"
    """<p>Relevance score indicating how well this entity matches the query.</p>"""
    properties: NotRequired["capo_context.types.metadata.Metadata"]
    """<p>Arbitrary key-value properties stored on the entity.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchAgentContextResultEntity) -> dict:
    out: dict = {}
    if "node_id" in value:
        out["nodeId"] = value["node_id"]
    if "edge_id" in value:
        import capo_context.types.edge_identifier

        out["edgeId"] = capo_context.types.edge_identifier.serialize_cbor(
            value["edge_id"]
        )
    import capo_context.types.entity_type

    out["entityType"] = capo_context.types.entity_type.serialize_cbor(
        value["entity_type"]
    )
    if "summary" in value:
        out["summary"] = value["summary"]
    out["score"] = value["score"]
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata.serialize_cbor(
            value["properties"]
        )
    return out


def deserialize_cbor(data: dict) -> SearchAgentContextResultEntity:
    out: SearchAgentContextResultEntity = {}  # type: ignore[typeddict-item]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("edgeId") is not None:
        import capo_context.types.edge_identifier

        out["edge_id"] = capo_context.types.edge_identifier.deserialize_cbor(
            data["edgeId"]
        )
    if data.get("entityType") is not None:
        import capo_context.types.entity_type

        out["entity_type"] = capo_context.types.entity_type.deserialize_cbor(
            data["entityType"]
        )
    else:
        import typing

        out["entity_type"] = typing.cast(
            "capo_context.types.entity_type.EntityType", ""
        )
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    else:
        out["score"] = 0.0
    if data.get("properties") is not None:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata.deserialize_cbor(
            data["properties"]
        )
    return out


def redact_sensitive(value: SearchAgentContextResultEntity) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "summary" in value:
        out["summary"] = "*** Sensitive Data Redacted ***"
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata.redact_sensitive(
            value["properties"]
        )
    return out
